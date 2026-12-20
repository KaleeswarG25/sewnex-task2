# Original-to-Output Workflow (Synthetic Data)

Original input : practice-data.csv   (24 records, 5 fields - UNCHANGED)
Working copy   : mock-input.json     (same 24 records, JSON format)
Working output : validation-log.txt  (real observed gate output)
                 validation-template.csv (filled T01-T03)

## CI gates
- Lint gate : lint.py  -> schema/field/type checks
- Test gate : test_gate.py -> stage/status/duration constraints

No original value was altered, replaced, or dropped.