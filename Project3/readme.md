Plan a 3-day trip to Tokyo


## Graph

                    ┌─────────────┐
                    │    START    │
                    └──────┬──────┘
                           │
                           ▼
                 ┌──────────────────┐
                 │     Planner      │
                 │ Create/Recreate  │
                 │      Plan        │
                 └────────┬─────────┘
                          │
                          ▼
                 ┌──────────────────┐
                 │     Executor     │
                 │ Execute One Step │
                 └────────┬─────────┘
                          │
              ┌───────────┴────────────┐
              │                        │
              ▼                        ▼
        Step Success              Step Failed
              │                        │
              ▼                        ▼
     More Steps Left?          Planner (Replan)
         ┌────┴────┐
         │         │
         ▼         ▼
     Executor      END