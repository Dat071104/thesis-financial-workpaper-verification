"""Single-writer transactional reservations, holds, and generation reconciliation."""
from contextlib import contextmanager
from decimal import Decimal
from pathlib import Path
import sqlite3

from d4.common import StopError, canonical

def units(value):
    value = Decimal(str(value))
    if not value.is_finite() or value < 0 or value * 1000000000 != int(value * 1000000000):
        raise ValueError('INVALID_COST')
    return int(value * 1000000000)

class SpendLedger:
    def __init__(self, path, writer_id, cap='20.00', admission_fraction='0.80'):
        self.path = Path(path)
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.writer_id = str(writer_id)
        self.limit = units(Decimal(str(cap)) * Decimal(str(admission_fraction)))
        self.cap = units(cap)
        with self._db() as db:
            db.execute('CREATE TABLE IF NOT EXISTS owner (singleton INTEGER PRIMARY KEY CHECK(singleton=1), writer TEXT NOT NULL, cap INTEGER, threshold INTEGER)')
            db.execute('INSERT OR IGNORE INTO owner VALUES(1,?,?,?)', (self.writer_id, self.cap, self.limit))
            if db.execute('SELECT writer,cap,threshold FROM owner').fetchone() != (self.writer_id,self.cap,self.limit):
                raise StopError('LEDGER_WRITER_OR_CAP_MISMATCH')
            db.execute('CREATE TABLE IF NOT EXISTS holds (phase TEXT PRIMARY KEY, remaining INTEGER, opened INTEGER)')
            db.execute('CREATE TABLE IF NOT EXISTS requests (id TEXT PRIMARY KEY, phase TEXT, ceiling INTEGER, held INTEGER, state TEXT, cost INTEGER, generation TEXT UNIQUE, usage TEXT)')
            db.execute('CREATE TABLE IF NOT EXISTS events (seq INTEGER PRIMARY KEY, action TEXT, id TEXT, amount INTEGER)')

    @contextmanager
    def _db(self):
        db = sqlite3.connect(self.path, timeout=30, isolation_level=None)
        try:
            db.execute('BEGIN IMMEDIATE')
            yield db
            db.commit()
        except BaseException:
            db.rollback()
            raise
        finally:
            db.close()

    def _totals(self, db):
        settled = db.execute("SELECT COALESCE(SUM(cost),0) FROM requests WHERE state='SETTLED'").fetchone()[0]
        flying = db.execute("SELECT COALESCE(SUM(ceiling),0) FROM requests WHERE state='RESERVED'").fetchone()[0]
        holds = db.execute('SELECT COALESCE(SUM(remaining),0) FROM holds WHERE opened=1').fetchone()[0]
        return settled, flying, holds

    def hold(self, phase, ceiling):
        amount = units(ceiling)
        with self._db() as db:
            if sum(self._totals(db)) + amount > self.limit:
                raise StopError('SPEND_ADMISSION_STOP')
            db.execute('INSERT INTO holds VALUES(?,?,1)', (phase, amount))
            db.execute('INSERT INTO events(action,id,amount) VALUES(?,?,?)', ('HOLD',phase,amount))

    def reserve(self, request_id, ceiling, phase='build'):
        amount = units(ceiling)
        with self._db() as db:
            if request_id is None:
                next_event=db.execute('SELECT COALESCE(MAX(seq),0)+1 FROM events').fetchone()[0]
                request_id=f'{phase}:{next_event:08d}'
            settled, flying, holds = self._totals(db)
            row = db.execute('SELECT remaining,opened FROM holds WHERE phase=?', (phase,)).fetchone()
            held = min(amount, row[0]) if row and row[1] else 0
            if settled + flying + holds >= self.limit or settled + flying + holds + amount - held > self.limit:
                raise StopError('SPEND_ADMISSION_STOP')
            db.execute('INSERT INTO requests VALUES(?,?,?,?,?,NULL,NULL,NULL)', (request_id,phase,amount,held,'RESERVED'))
            if held:
                db.execute('UPDATE holds SET remaining=remaining-? WHERE phase=?', (held,phase))
            db.execute('INSERT INTO events(action,id,amount) VALUES(?,?,?)', ('RESERVED',request_id,amount))
        return request_id

    def receipt(self, request_id, generation_id, usage):
        """Persist usage before parsing. Missing cost keeps the full reservation open."""
        with self._db() as db:
            row = db.execute('SELECT state FROM requests WHERE id=?',(request_id,)).fetchone()
            if not row or row[0] != 'RESERVED':
                raise StopError('UNKNOWN_RESERVATION')
            db.execute('UPDATE requests SET generation=?,usage=? WHERE id=?',
                       (generation_id, canonical(usage).decode('utf-8'),request_id))

    def settle(self, request_id, cost, generation_id):
        actual = units(cost)
        exceeded = False
        with self._db() as db:
            row = db.execute('SELECT phase,ceiling,held,state,generation,cost FROM requests WHERE id=?',(request_id,)).fetchone()
            if not row or not generation_id or (row[4] and generation_id != row[4]):
                raise StopError('GENERATION_RECONCILIATION_MISMATCH')
            phase, ceiling, held, state, previous_generation, previous_cost = row
            if state == 'SETTLED':
                if previous_cost == actual and previous_generation == generation_id:
                    return
                raise StopError('RECONCILIATION_NOT_IDEMPOTENT')
            db.execute("UPDATE requests SET state='SETTLED',cost=?,generation=? WHERE id=?", (actual,generation_id,request_id))
            opened = db.execute('SELECT opened FROM holds WHERE phase=?',(phase,)).fetchone()
            if opened and opened[0]:
                returned = max(0, ceiling-actual)
                db.execute('UPDATE holds SET remaining=remaining+? WHERE phase=?', (returned,phase))
                db.execute('INSERT INTO events(action,id,amount) VALUES(?,?,?)', ('HOLD_RETURN',phase,returned))
            db.execute('INSERT INTO events(action,id,amount) VALUES(?,?,?)', ('SETTLED',request_id,actual))
            exceeded = actual > ceiling or sum(self._totals(db)) >= self.limit
        if exceeded:
            raise StopError('SPEND_LIMIT_OR_RESERVATION_EXCEEDED')

    def close_phase(self, phase):
        with self._db() as db:
            row = db.execute('SELECT remaining FROM holds WHERE phase=?',(phase,)).fetchone()
            if row:
                db.execute('UPDATE holds SET remaining=0,opened=0 WHERE phase=?',(phase,))
                db.execute('INSERT INTO events(action,id,amount) VALUES(?,?,?)', ('RELEASED',phase,row[0]))

    def snapshot(self):
        with self._db() as db:
            settled, flying, holds = self._totals(db)
            return {'settled': str(Decimal(settled)/1000000000),
                    'reserved':str(Decimal(flying)/1000000000), 'holds':str(Decimal(holds)/1000000000),
                    'requests':[dict(zip(('id','phase','ceiling','held','state','cost','generation_id','usage'),row))
                                for row in db.execute('SELECT * FROM requests ORDER BY id')]}
