"""Typed evidence contract. Missing or malformed support never authorizes a patch."""
import ast
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
import re

from d4.common import load_params, StopError
from d4.extract.normalize import text, number, equivalent

LEVELS = ('NONE', 'WEAK', 'STRONG')

@dataclass(frozen=True)
class EvidenceResult:
    before: str
    after: str
    passed: bool
    reasons: tuple
    scopes: tuple = ()
    text_choice: str | None = None

def validate_decision(value):
    if not isinstance(value, dict):
        raise ValueError('DECISION_NOT_OBJECT')
    choices = {'forced_choice': {'A','B'},
               'verdict': {'A_SUPPORTED','B_SUPPORTED','BOTH_UNSUPPORTED','CANNOT_DETERMINE'},
               'evidence_level': set(LEVELS), 'self_confidence': {'HIGH','MEDIUM','LOW'},
               'evidence_type': {'VALUE','COMPUTED','TEXT'}}
    for key, allowed in choices.items():
        if value.get(key) not in allowed:
            raise ValueError('INVALID_' + key.upper())
    citations = value.get('citations')
    if not isinstance(citations, list):
        raise ValueError('CITATIONS_REQUIRED')
    if value['evidence_level']=='STRONG' and not citations:
        raise ValueError('STRONG_CITATION_REQUIRED')
    for citation in citations + value.get('operands', []):
        if not isinstance(citation, dict) or not all(isinstance(citation.get(k), str) and citation[k].strip()
                for k in ('file','page_or_sheet','cell_or_line','quote')):
            raise ValueError('INVALID_CITATION')
        if len(citation['quote']) > load_params()['adjudication']['citation_max_chars']:
            raise ValueError('QUOTE_TOO_LONG')
        if '\\' in citation['file'] or '..' in citation['file'].split('/') or citation['file'].startswith('/'):
            raise ValueError('CITATION_PATH_INVALID')
    if value['evidence_type'] == 'COMPUTED':
        if not isinstance(value.get('operands'), list) or not value['operands'] or not isinstance(value.get('expression'), str):
            raise ValueError('COMPUTED_FIELDS_REQUIRED')
    return value

def safe_expression(expression, operands):
    """Decimal-only arithmetic over o0, o1, ...; no eval, attributes, or indexing."""
    if not isinstance(expression, str) or len(expression) > 2000:
        raise ValueError('EXPRESSION_SIZE')
    expression = expression.replace('\u00d7', '*').replace('\u00f7','/').replace('\u2212','-')
    tree = ast.parse(expression, mode='eval')
    if sum(1 for _ in ast.walk(tree)) > 200:
        raise ValueError('EXPRESSION_COMPLEXITY')
    def run(node):
        if isinstance(node, ast.Expression):
            return run(node.body)
        if isinstance(node, ast.Name) and re.fullmatch(r'o\d+', node.id):
            return Decimal(str(operands[int(node.id[1:])]))
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return Decimal(str(node.value))
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
            return run(node.operand) * (-1 if isinstance(node.op, ast.USub) else 1)
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Add, ast.Sub, ast.Mult, ast.Div)):
            a, b = run(node.left), run(node.right)
            if isinstance(node.op, ast.Add): return a+b
            if isinstance(node.op, ast.Sub): return a-b
            if isinstance(node.op, ast.Mult): return a*b
            return a/b
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and not node.keywords:
            args = [run(n) for n in node.args]
            if node.func.id == 'SUM' and args: return sum(args, Decimal(0))
            if node.func.id == 'ABS' and len(args) == 1: return abs(args[0])
            if node.func.id == 'ROUND' and len(args) == 2 and args[1] == int(args[1]) and abs(args[1]) <= 15:
                return args[0].quantize(Decimal(10)**-int(args[1]), rounding=ROUND_HALF_UP)
        raise ValueError('FORBIDDEN_EXPRESSION')
    result = run(tree)
    if not result.is_finite() or result.adjusted() > 100:
        raise ValueError('NONFINITE_EXPRESSION')
    return result

def _contains_value(quote, value, scale=1):
    target = number(value, scale=scale)
    if target is not None:
        tokens = re.findall(r'\(?[+-]?(?:\d[\d,]*(?:\.\d+)?|\.\d+)\)?%?', quote)
        return any(number(token) == target for token in tokens)
    normalized = text(value)
    return bool(normalized) and normalized in text(quote)

def _citation(index, citation, labels, periods, value=None, scale=1):
    matches = index.at(citation['file'], citation['page_or_sheet'], citation['cell_or_line'])
    if not matches or not any(text(citation['quote']) in text(r.value) for r in matches):
        return False, 'QUOTE_OR_ADDRESS_NOT_FOUND', None
    record = next(r for r in matches if text(citation['quote']) in text(r.value))
    if value is not None and not _contains_value(citation['quote'], value, scale):
        return False, 'VALUE_NOT_IN_QUOTE', None
    scopes = [('quote', citation['quote'])]
    if record.kind == 'xlsx':
        scopes.extend([('same_row', record.row_context), ('column_header', record.column_header), ('title_block',record.title_block)])
    elif record.kind == 'pdf':
        scopes.append(('same_page', ' '.join(r.value for r in index.records if r.file == record.file and r.page_or_sheet == record.page_or_sheet)))
    context = text(' '.join(content for _, content in scopes))
    if not labels or not any(text(label) and text(label) in context for label in labels):
        return False, 'CONTEXT_LABEL_MISSING', None
    if any(text(period) not in context for period in periods):
        return False, 'CONTEXT_PERIOD_MISSING', None
    used = tuple(name for name, content in scopes if any(text(label) in text(content) for label in labels) or
                 any(text(period) in text(content) for period in periods))
    return True, '', '+'.join(used)

def check(decision, block, index, payload, text_support=None):
    validate_decision(decision)
    before = decision['evidence_level']
    reasons, scopes, text_choice = [], [], None
    chosen = payload[decision['forced_choice']]
    citations = decision['citations']
    def cite(citation, value=None, scale=None):
        ok, reason, scope = _citation(index, citation, block.labels, block.periods, value, block.scale if scale is None else scale)
        if scope: scopes.append(scope)
        return ok, reason
    if not citations:
        reasons.append('NO_CITATIONS')
    for citation in citations:
        ok, reason = cite(citation)
        if not ok: reasons.append(reason)
    if decision['evidence_type'] == 'VALUE':
        for option in chosen:
            if not any(cite(c, option['value'])[0] for c in citations):
                reasons.append('CHOSEN_VALUE_UNSUPPORTED')
    elif decision['evidence_type'] == 'COMPUTED':
        values = []
        for operand in decision['operands']:
            value = operand.get('value')
            ok, reason = cite(operand, value, scale=1)
            parsed = number(value)
            if not ok or parsed is None:
                reasons.append(reason or 'OPERAND_VALUE_REQUIRED')
            else:
                values.append(parsed)
        try:
            computed = safe_expression(decision['expression'], values)
            if len(chosen) != 1 or not equivalent(computed, chosen[0]['value'], block.changes[0].number_format):
                reasons.append('COMPUTED_RESULT_MISMATCH')
        except (ValueError, SyntaxError, IndexError, ArithmeticError):
            reasons.append('COMPUTED_EXPRESSION_INVALID')
    else:
        if text_support is None:
            reasons.append('TEXT_SESSION_MISSING')
        elif not reasons:
            # The independent session receives no adjudicator verdict, confidence, or rationale.
            try:
                text_choice = text_support('\n'.join(c['quote'] for c in citations), payload['A'], payload['B'])
            except StopError:
                raise
            except Exception:
                reasons.append('TEXT_SESSION_INFRA')
            if text_choice not in ('A','B') or text_choice != decision['forced_choice']:
                reasons.append('TEXT_CHECK_DISAGREED')
    after = LEVELS[max(0, LEVELS.index(before)-1)] if reasons else before
    return EvidenceResult(before, after, not reasons, tuple(sorted(set(reasons))), tuple(sorted(set(scopes))), text_choice)
