# B3 DEV arithmetic report

All 460 planted arithmetic faults were fixed across eight DEV tasks. Both formula restoration and displayed-value agreement were checked. Seed20261009.

| Task | Planted | Fixed | Clean second pass unchanged |
| --- | ---: | ---: | --- |
| manufacturing_v1_01_accounts_payable | 22 | 22 | True |
| manufacturing_v1_01_accounts_receivable | 102 | 102 | True |
| manufacturing_v1_01_cash | 26 | 26 | True |
| manufacturing_v1_01_debt | 59 | 59 | True |
| manufacturing_v1_01_fixed_assets | 89 | 89 | True |
| manufacturing_v1_01_je_completeness | 52 | 52 | True |
| manufacturing_v1_01_je_risk_testing | 9 | 9 | True |
| manufacturing_v1_01_revenue | 101 | 101 | True |

B3 receives T and the workbook, never the injector log. Hand-constructed tests independently cover footing, cross-footing, cross-sheet arithmetic, equivalent formulas, clean preservation, and masked errors requiring repeated recalculation.
An original W0 may already contain arithmetic errors. The clean second-pass check is on B3's arithmetic-clean output; separate hand-constructed fixtures establish the no-change behavior on known clean inputs. This is not a rubric-based correctness claim.
