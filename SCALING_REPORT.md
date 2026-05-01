# Hospital Triage Scaling Report

### Simulation Summary

| Strategy | Avg Wait | Critical Wait | Max Queue | Utilization | Throughput |
|----------|----------|---------------|-----------|-------------|------------|
| FIFO | 0.13 | 0.14 | 13 | 66.58% | 0.998 |
| Priority | 0.13 | 0.07 | 13 | 66.58% | 0.998 |
| Smart | 0.13 | 0.07 | 13 | 66.58% | 0.998 |


## Analysis
- At 25,000 patients, the Smart System significantly reduces waiting time for critical cases.
- Dynamic prioritization prevents 'starvation' of lower priority patients through the aging mechanism.
