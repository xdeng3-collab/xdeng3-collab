## E1: loss model vs stationary loss (all agents broadcast every tick)

### map = random

| config | n | throughput | blocked_per_step | mean_aoi_near |
|---|---|---|---|---|
|   ge p=0.1 L=20 | 5 | 0.798 ± 0.507 | 12.101 ± 1.226 | 2.090 ± 0.121 |
|   ge p=0.1 L=5 | 5 | 1.865 ± 0.318 | 4.175 ± 2.881 | 0.511 ± 0.024 |
|   ge p=0.3 L=20 | 5 | 0.588 ± 0.199 | 17.606 ± 1.606 | 6.065 ± 0.138 |
|   ge p=0.3 L=5 | 5 | 1.073 ± 0.649 | 12.175 ± 3.099 | 1.503 ± 0.016 |
|   ge p=0.5 L=20 | 5 | 0.452 ± 0.109 | 19.703 ± 1.698 | 10.070 ± 0.402 |
|   ge p=0.5 L=5 | 5 | 1.122 ± 0.172 | 13.101 ± 3.334 | 2.500 ± 0.049 |
|  iid p=0.1 | 5 | 2.314 ± 0.129 | 1.267 ± 0.422 | 0.111 ± 0.002 |
|  iid p=0.3 | 5 | 1.847 ± 0.423 | 4.913 ± 3.293 | 0.429 ± 0.004 |
|  iid p=0.5 | 5 | 1.743 ± 0.345 | 6.717 ± 2.872 | 1.002 ± 0.004 |
| none p=0.0 | 5 | 2.371 ± 0.115 | 0.000 ± 0.000 | 0.000 ± 0.000 |

### map = warehouse

| config | n | throughput | blocked_per_step | mean_aoi_near |
|---|---|---|---|---|
|   ge p=0.1 L=20 | 5 | 0.898 ± 0.176 | 10.767 ± 1.973 | 2.088 ± 0.280 |
|   ge p=0.1 L=5 | 5 | 1.458 ± 0.114 | 4.302 ± 1.240 | 0.506 ± 0.030 |
|   ge p=0.3 L=20 | 5 | 0.418 ± 0.056 | 16.374 ± 1.300 | 5.956 ± 0.118 |
|   ge p=0.3 L=5 | 5 | 0.968 ± 0.346 | 10.368 ± 3.611 | 1.499 ± 0.019 |
|   ge p=0.5 L=20 | 5 | 0.347 ± 0.059 | 19.923 ± 2.049 | 10.161 ± 0.415 |
|   ge p=0.5 L=5 | 5 | 0.757 ± 0.328 | 12.998 ± 1.870 | 2.480 ± 0.044 |
|  iid p=0.1 | 5 | 1.610 ± 0.060 | 1.679 ± 0.425 | 0.111 ± 0.001 |
|  iid p=0.3 | 5 | 1.353 ± 0.133 | 5.087 ± 1.195 | 0.430 ± 0.004 |
|  iid p=0.5 | 5 | 1.166 ± 0.106 | 8.188 ± 1.404 | 1.002 ± 0.008 |
| none p=0.0 | 5 | 1.729 ± 0.030 | 0.000 ± 0.000 | 0.000 ± 0.000 |

Paired: GE vs i.i.d. at equal p (same map/seed)

- random p=0.1 GE(L=5) vs iid: Δthroughput = -0.450 ± 0.257 (relative -19.6% ± 11.3%), n=5 pairs, b>a in 0/5
- random p=0.1 GE(L=20) vs iid: Δthroughput = -1.517 ± 0.394 (relative -66.1% ± 20.6%), n=5 pairs, b>a in 0/5
- random p=0.3 GE(L=5) vs iid: Δthroughput = -0.774 ± 0.693 (relative -41.7% ± 36.7%), n=5 pairs, b>a in 1/5
- random p=0.3 GE(L=20) vs iid: Δthroughput = -1.259 ± 0.277 (relative -68.4% ± 6.6%), n=5 pairs, b>a in 0/5
- random p=0.5 GE(L=5) vs iid: Δthroughput = -0.621 ± 0.251 (relative -35.0% ± 9.7%), n=5 pairs, b>a in 0/5
- random p=0.5 GE(L=20) vs iid: Δthroughput = -1.291 ± 0.251 (relative -74.1% ± 3.0%), n=5 pairs, b>a in 0/5
- warehouse p=0.1 GE(L=5) vs iid: Δthroughput = -0.152 ± 0.115 (relative -9.4% ± 7.1%), n=5 pairs, b>a in 0/5
- warehouse p=0.1 GE(L=20) vs iid: Δthroughput = -0.711 ± 0.142 (relative -44.3% ± 9.9%), n=5 pairs, b>a in 0/5
- warehouse p=0.3 GE(L=5) vs iid: Δthroughput = -0.385 ± 0.334 (relative -28.5% ± 26.5%), n=5 pairs, b>a in 0/5
- warehouse p=0.3 GE(L=20) vs iid: Δthroughput = -0.935 ± 0.169 (relative -68.9% ± 6.0%), n=5 pairs, b>a in 0/5
- warehouse p=0.5 GE(L=5) vs iid: Δthroughput = -0.409 ± 0.342 (relative -34.8% ± 27.4%), n=5 pairs, b>a in 0/5
- warehouse p=0.5 GE(L=20) vs iid: Δthroughput = -0.819 ± 0.103 (relative -70.2% ± 5.3%), n=5 pairs, b>a in 0/5

## E2: who transmits under a per-tick budget

### map = random, loss = none

| config | n | throughput | blocked_per_step | mean_aoi_near |
|---|---|---|---|---|
| budget=0.125 aoi | 5 | 1.174 ± 0.365 | 14.383 ± 2.734 | 3.500 ± 0.002 |
| budget=0.125 random | 5 | 0.779 ± 0.280 | 17.780 ± 2.687 | 7.005 ± 0.153 |
| budget=0.125 risk | 5 | 0.051 ± 0.070 | 24.279 ± 4.126 | 146.080 ± 14.491 |
| budget=0.125 riskaoi | 5 | 1.287 ± 0.236 | 11.227 ± 1.192 | 2.963 ± 0.038 |
| budget=0.125 roundrobin | 5 | 1.049 ± 0.548 | 13.525 ± 2.871 | 3.499 ± 0.003 |
| budget=0.250 aoi | 5 | 1.507 ± 0.462 | 10.389 ± 2.859 | 1.500 ± 0.001 |
| budget=0.250 random | 5 | 1.150 ± 0.462 | 12.617 ± 2.417 | 3.008 ± 0.099 |
| budget=0.250 risk | 5 | 0.532 ± 0.586 | 16.084 ± 4.175 | 53.516 ± 42.126 |
| budget=0.250 riskaoi | 5 | 1.458 ± 0.336 | 6.655 ± 3.479 | 1.225 ± 0.053 |
| budget=0.250 roundrobin | 5 | 1.696 ± 0.325 | 8.416 ± 2.248 | 1.500 ± 0.001 |

### map = random, loss = ge

| config | n | throughput | blocked_per_step | mean_aoi_near |
|---|---|---|---|---|
| budget=0.125 aoi | 5 | 0.609 ± 0.316 | 18.509 ± 0.647 | 8.458 ± 0.031 |
| budget=0.125 random | 5 | 0.493 ± 0.126 | 20.477 ± 1.897 | 12.908 ± 0.203 |
| budget=0.125 risk | 5 | 0.070 ± 0.128 | 25.578 ± 5.489 | 136.006 ± 39.573 |
| budget=0.125 riskaoi | 5 | 0.612 ± 0.186 | 18.043 ± 2.818 | 9.605 ± 0.236 |
| budget=0.125 roundrobin | 5 | 0.634 ± 0.315 | 18.347 ± 2.369 | 8.389 ± 0.102 |
| budget=0.250 aoi | 5 | 0.736 ± 0.231 | 15.983 ± 2.087 | 5.348 ± 0.075 |
| budget=0.250 random | 5 | 0.603 ± 0.230 | 18.402 ± 1.651 | 7.284 ± 0.079 |
| budget=0.250 risk | 5 | 0.090 ± 0.050 | 21.224 ± 4.066 | 99.077 ± 6.165 |
| budget=0.250 riskaoi | 5 | 0.802 ± 0.248 | 16.545 ± 2.491 | 6.312 ± 0.305 |
| budget=0.250 roundrobin | 5 | 0.743 ± 0.298 | 17.478 ± 2.206 | 5.285 ± 0.074 |

### map = warehouse, loss = none

| config | n | throughput | blocked_per_step | mean_aoi_near |
|---|---|---|---|---|
| budget=0.125 aoi | 5 | 0.854 ± 0.139 | 13.040 ± 1.102 | 3.500 ± 0.005 |
| budget=0.125 random | 5 | 0.625 ± 0.082 | 15.651 ± 1.246 | 7.183 ± 0.293 |
| budget=0.125 risk | 5 | 0.069 ± 0.048 | 20.502 ± 2.600 | 134.901 ± 29.333 |
| budget=0.125 riskaoi | 5 | 0.912 ± 0.093 | 11.175 ± 1.290 | 2.911 ± 0.028 |
| budget=0.125 roundrobin | 5 | 0.835 ± 0.215 | 12.625 ± 1.228 | 3.501 ± 0.004 |
| budget=0.250 aoi | 5 | 1.117 ± 0.196 | 9.394 ± 2.029 | 1.502 ± 0.002 |
| budget=0.250 random | 5 | 0.732 ± 0.388 | 12.994 ± 1.409 | 2.985 ± 0.155 |
| budget=0.250 risk | 5 | 0.197 ± 0.137 | 14.484 ± 1.722 | 66.031 ± 25.290 |
| budget=0.250 riskaoi | 5 | 1.272 ± 0.063 | 7.150 ± 0.710 | 1.183 ± 0.012 |
| budget=0.250 roundrobin | 5 | 1.107 ± 0.204 | 9.793 ± 1.876 | 1.500 ± 0.002 |

### map = warehouse, loss = ge

| config | n | throughput | blocked_per_step | mean_aoi_near |
|---|---|---|---|---|
| budget=0.125 aoi | 5 | 0.431 ± 0.067 | 17.504 ± 1.167 | 8.441 ± 0.155 |
| budget=0.125 random | 5 | 0.376 ± 0.105 | 19.147 ± 2.187 | 13.265 ± 0.505 |
| budget=0.125 risk | 5 | 0.035 ± 0.027 | 25.353 ± 7.155 | 126.453 ± 18.132 |
| budget=0.125 riskaoi | 5 | 0.386 ± 0.044 | 17.832 ± 0.975 | 10.170 ± 0.443 |
| budget=0.125 roundrobin | 5 | 0.430 ± 0.073 | 19.608 ± 1.113 | 8.476 ± 0.162 |
| budget=0.250 aoi | 5 | 0.559 ± 0.102 | 16.670 ± 1.046 | 5.395 ± 0.121 |
| budget=0.250 random | 5 | 0.443 ± 0.211 | 17.591 ± 2.169 | 7.352 ± 0.154 |
| budget=0.250 risk | 5 | 0.122 ± 0.124 | 20.574 ± 4.671 | 74.859 ± 29.706 |
| budget=0.250 riskaoi | 5 | 0.426 ± 0.093 | 17.346 ± 2.935 | 6.624 ± 0.297 |
| budget=0.250 roundrobin | 5 | 0.522 ± 0.083 | 17.454 ± 2.296 | 5.285 ± 0.151 |

Paired comparisons (same map/seed/budget/loss)

- random none budget=0.125 riskaoi vs roundrobin: Δthroughput = +0.239 ± 0.375 (relative +38.3% ± 65.2%), n=5 pairs, b>a in 3/5
- random none budget=0.125 riskaoi vs aoi: Δthroughput = +0.114 ± 0.206 (relative +12.3% ± 18.9%), n=5 pairs, b>a in 4/5
- random none budget=0.125 riskaoi vs risk: Δthroughput = +1.236 ± 0.261 (relative +4439.3% ± 3470.6%), n=5 pairs, b>a in 5/5
- random none budget=0.25 riskaoi vs roundrobin: Δthroughput = -0.238 ± 0.558 (relative -11.5% ± 29.7%), n=5 pairs, b>a in 1/5
- random none budget=0.25 riskaoi vs aoi: Δthroughput = -0.049 ± 0.666 (relative +2.5% ± 40.3%), n=5 pairs, b>a in 3/5
- random none budget=0.25 riskaoi vs risk: Δthroughput = +0.926 ± 0.385 (relative +508.5% ± 703.0%), n=5 pairs, b>a in 5/5
- random ge budget=0.125 riskaoi vs roundrobin: Δthroughput = -0.022 ± 0.392 (relative +9.7% ± 65.1%), n=5 pairs, b>a in 3/5
- random ge budget=0.125 riskaoi vs aoi: Δthroughput = +0.003 ± 0.135 (relative +7.0% ± 25.8%), n=5 pairs, b>a in 4/5
- random ge budget=0.125 riskaoi vs risk: Δthroughput = +0.542 ± 0.221 (relative +2128.6% ± 1833.1%), n=5 pairs, b>a in 5/5
- random ge budget=0.25 riskaoi vs roundrobin: Δthroughput = +0.059 ± 0.193 (relative +13.7% ± 44.4%), n=5 pairs, b>a in 3/5
- random ge budget=0.25 riskaoi vs aoi: Δthroughput = +0.066 ± 0.203 (relative +11.3% ± 36.9%), n=5 pairs, b>a in 4/5
- random ge budget=0.25 riskaoi vs risk: Δthroughput = +0.712 ± 0.212 (relative +877.2% ± 413.7%), n=5 pairs, b>a in 5/5
- warehouse none budget=0.125 riskaoi vs roundrobin: Δthroughput = +0.077 ± 0.274 (relative +14.8% ± 42.1%), n=5 pairs, b>a in 3/5
- warehouse none budget=0.125 riskaoi vs aoi: Δthroughput = +0.058 ± 0.133 (relative +7.8% ± 15.9%), n=5 pairs, b>a in 3/5
- warehouse none budget=0.125 riskaoi vs risk: Δthroughput = +0.843 ± 0.126 (relative +1661.5% ± 1259.3%), n=5 pairs, b>a in 5/5
- warehouse none budget=0.25 riskaoi vs roundrobin: Δthroughput = +0.165 ± 0.173 (relative +16.5% ± 17.4%), n=5 pairs, b>a in 4/5
- warehouse none budget=0.25 riskaoi vs aoi: Δthroughput = +0.155 ± 0.173 (relative +15.8% ± 21.0%), n=5 pairs, b>a in 5/5
- warehouse none budget=0.25 riskaoi vs risk: Δthroughput = +1.075 ± 0.158 (relative +1032.1% ± 1540.7%), n=5 pairs, b>a in 5/5
- warehouse ge budget=0.125 riskaoi vs roundrobin: Δthroughput = -0.044 ± 0.111 (relative -7.8% ± 28.5%), n=5 pairs, b>a in 1/5
- warehouse ge budget=0.125 riskaoi vs aoi: Δthroughput = -0.046 ± 0.079 (relative -9.5% ± 17.9%), n=5 pairs, b>a in 1/5
- warehouse ge budget=0.125 riskaoi vs risk: Δthroughput = +0.351 ± 0.039 (relative +1603.8% ± 1790.9%), n=5 pairs, b>a in 5/5
- warehouse ge budget=0.25 riskaoi vs roundrobin: Δthroughput = -0.097 ± 0.104 (relative -17.7% ± 20.0%), n=5 pairs, b>a in 1/5
- warehouse ge budget=0.25 riskaoi vs aoi: Δthroughput = -0.134 ± 0.084 (relative -23.7% ± 14.3%), n=5 pairs, b>a in 0/5
- warehouse ge budget=0.25 riskaoi vs risk: Δthroughput = +0.303 ± 0.092 (relative +881.7% ± 1321.7%), n=5 pairs, b>a in 5/5

## E3: sensitivity, sensing radius 3

### map = random

| config | n | throughput | blocked_per_step | mean_aoi_near |
|---|---|---|---|---|
|   ge p=0.1 L=20 | 5 | 1.397 ± 0.334 | 7.290 ± 1.187 | 2.020 ± 0.192 |
|   ge p=0.3 L=20 | 5 | 1.046 ± 0.324 | 11.728 ± 2.171 | 6.058 ± 0.073 |
|  iid p=0.1 | 5 | 2.255 ± 0.288 | 0.021 ± 0.020 | 0.111 ± 0.002 |
|  iid p=0.3 | 5 | 2.207 ± 0.457 | 0.334 ± 0.173 | 0.427 ± 0.002 |
| none p=0.0 | 5 | 2.371 ± 0.115 | 0.000 ± 0.000 | 0.000 ± 0.000 |

### map = warehouse

| config | n | throughput | blocked_per_step | mean_aoi_near |
|---|---|---|---|---|
|   ge p=0.1 L=20 | 5 | 1.024 ± 0.293 | 7.434 ± 2.627 | 1.973 ± 0.171 |
|   ge p=0.3 L=20 | 5 | 0.701 ± 0.137 | 12.689 ± 2.898 | 6.203 ± 0.324 |
|  iid p=0.1 | 5 | 1.675 ± 0.093 | 0.243 ± 0.171 | 0.112 ± 0.002 |
|  iid p=0.3 | 5 | 1.638 ± 0.080 | 1.017 ± 0.368 | 0.430 ± 0.006 |
| none p=0.0 | 5 | 1.729 ± 0.030 | 0.000 ± 0.000 | 0.000 ± 0.000 |

- sense=3 random p=0.1 GE(L=20) vs iid: Δthroughput = -0.858 ± 0.297 (relative -38.1% ± 12.3%), n=5 pairs, b>a in 0/5
- sense=3 random p=0.3 GE(L=20) vs iid: Δthroughput = -1.161 ± 0.416 (relative -52.3% ± 12.2%), n=5 pairs, b>a in 0/5
- sense=3 warehouse p=0.1 GE(L=20) vs iid: Δthroughput = -0.651 ± 0.360 (relative -38.4% ± 20.2%), n=5 pairs, b>a in 0/5
- sense=3 warehouse p=0.3 GE(L=20) vs iid: Δthroughput = -0.937 ± 0.080 (relative -57.3% ± 6.7%), n=5 pairs, b>a in 0/5
## E4: is it burstiness, or just higher mean AoI?

### map = random

| config | n | throughput | mean_aoi_near | stale_near_frac | mutual_stale_near_frac |
|---|---|---|---|---|---|
|   ge p=0.1 L=20 | 5 | 0.798 ± 0.507 | 2.090 ± 0.121 | 0.092 ± 0.003 | 0.008 ± 0.001 |
|   ge p=0.1 L=5 | 5 | 1.865 ± 0.318 | 0.511 ± 0.024 | 0.065 ± 0.002 | 0.004 ± 0.001 |
|   ge p=0.3 L=20 | 5 | 0.588 ± 0.199 | 6.065 ± 0.138 | 0.274 ± 0.004 | 0.073 ± 0.005 |
|   ge p=0.3 L=5 | 5 | 1.073 ± 0.649 | 1.503 ± 0.016 | 0.192 ± 0.001 | 0.036 ± 0.002 |
|  iid p=0.1 | 5 | 2.314 ± 0.129 | 0.111 ± 0.002 | 0.001 ± 0.000 | 0.000 ± 0.000 |
|  iid p=0.3 | 5 | 1.847 ± 0.423 | 0.429 ± 0.004 | 0.027 ± 0.001 | 0.001 ± 0.000 |
|  iid p=0.5 | 5 | 1.743 ± 0.345 | 1.002 ± 0.004 | 0.125 ± 0.001 | 0.016 ± 0.000 |
|  iid p=0.6 | 5 | 1.151 ± 0.462 | 1.492 ± 0.007 | 0.215 ± 0.001 | 0.046 ± 0.001 |
|  iid p=0.7 | 5 | 1.311 ± 0.529 | 2.330 ± 0.028 | 0.343 ± 0.004 | 0.118 ± 0.003 |
|  iid p=0.8 | 5 | 0.921 ± 0.351 | 3.991 ± 0.017 | 0.511 ± 0.002 | 0.261 ± 0.003 |
|  iid p=0.9 | 5 | 0.579 ± 0.315 | 9.018 ± 0.065 | 0.729 ± 0.002 | 0.531 ± 0.004 |

### map = warehouse

| config | n | throughput | mean_aoi_near | stale_near_frac | mutual_stale_near_frac |
|---|---|---|---|---|---|
|   ge p=0.1 L=20 | 5 | 0.898 ± 0.176 | 2.088 ± 0.280 | 0.092 ± 0.006 | 0.008 ± 0.002 |
|   ge p=0.1 L=5 | 5 | 1.458 ± 0.114 | 0.506 ± 0.030 | 0.064 ± 0.004 | 0.004 ± 0.001 |
|   ge p=0.3 L=20 | 5 | 0.418 ± 0.056 | 5.956 ± 0.118 | 0.269 ± 0.004 | 0.073 ± 0.005 |
|   ge p=0.3 L=5 | 5 | 0.968 ± 0.346 | 1.499 ± 0.019 | 0.192 ± 0.003 | 0.037 ± 0.001 |
|  iid p=0.1 | 5 | 1.610 ± 0.060 | 0.111 ± 0.001 | 0.001 ± 0.000 | 0.000 ± 0.000 |
|  iid p=0.3 | 5 | 1.353 ± 0.133 | 0.430 ± 0.004 | 0.027 ± 0.001 | 0.001 ± 0.000 |
|  iid p=0.5 | 5 | 1.166 ± 0.106 | 1.002 ± 0.008 | 0.126 ± 0.002 | 0.016 ± 0.001 |
|  iid p=0.6 | 5 | 1.014 ± 0.157 | 1.503 ± 0.017 | 0.217 ± 0.002 | 0.047 ± 0.001 |
|  iid p=0.7 | 5 | 0.961 ± 0.132 | 2.339 ± 0.028 | 0.343 ± 0.003 | 0.119 ± 0.004 |
|  iid p=0.8 | 5 | 0.691 ± 0.135 | 4.012 ± 0.022 | 0.513 ± 0.002 | 0.264 ± 0.004 |
|  iid p=0.9 | 5 | 0.474 ± 0.068 | 9.048 ± 0.162 | 0.730 ± 0.002 | 0.533 ± 0.002 |

Per-map linear fits over all E4 runs (R^2 of throughput ~ a + b*x):

- random: mean_aoi_near: R^2 = 0.49
- random: log1p mean_aoi_near: R^2 = 0.65
- random: stale_near_frac: R^2 = 0.38
- random: log1p stale_near_frac: R^2 = 0.41
- random: mutual_stale_near_frac: R^2 = 0.25
- random: log1p mutual_stale_near_frac: R^2 = 0.26
- random: throughput ~ log1p(AoI_near) + GE: GE coef = -0.270 ± 0.197 (95% CI), AoI coef = -0.759
- warehouse: mean_aoi_near: R^2 = 0.71
- warehouse: log1p mean_aoi_near: R^2 = 0.87
- warehouse: stale_near_frac: R^2 = 0.56
- warehouse: log1p stale_near_frac: R^2 = 0.60
- warehouse: mutual_stale_near_frac: R^2 = 0.39
- warehouse: log1p mutual_stale_near_frac: R^2 = 0.41
- warehouse: throughput ~ log1p(AoI_near) + GE: GE coef = -0.065 ± 0.076 (95% CI), AoI coef = -0.542

## E5: AoI-gated planning (stale neighbours treated as obstacles)

### map = random

| config | n | throughput | blocked_per_step | mean_aoi_near |
|---|---|---|---|---|
| all   ge p=0.1 tau=0 | 5 | 0.798 ± 0.507 | 12.101 ± 1.226 | 2.090 ± 0.121 |
| all   ge p=0.1 tau=1 | 5 | 0.650 ± 0.321 | 13.717 ± 2.451 | 2.000 ± 0.071 |
| all   ge p=0.1 tau=2 | 5 | 0.581 ± 0.250 | 14.172 ± 2.745 | 2.109 ± 0.192 |
| all   ge p=0.1 tau=4 | 5 | 0.671 ± 0.234 | 12.499 ± 1.730 | 2.009 ± 0.125 |
| all   ge p=0.3 tau=0 | 5 | 0.588 ± 0.199 | 17.606 ± 1.606 | 6.065 ± 0.138 |
| all   ge p=0.3 tau=1 | 5 | 0.412 ± 0.146 | 11.592 ± 1.768 | 6.171 ± 0.299 |
| all   ge p=0.3 tau=2 | 5 | 0.397 ± 0.111 | 12.854 ± 2.138 | 6.023 ± 0.112 |
| all   ge p=0.3 tau=4 | 5 | 0.495 ± 0.190 | 12.750 ± 1.681 | 6.046 ± 0.085 |
| all  iid p=0.1 tau=0 | 5 | 2.314 ± 0.129 | 1.267 ± 0.422 | 0.111 ± 0.002 |
| all  iid p=0.1 tau=1 | 5 | 1.905 ± 0.508 | 4.967 ± 3.476 | 0.111 ± 0.003 |
| all  iid p=0.1 tau=2 | 5 | 1.993 ± 0.554 | 1.991 ± 2.101 | 0.112 ± 0.002 |
| all  iid p=0.1 tau=4 | 5 | 2.264 ± 0.299 | 1.295 ± 0.432 | 0.111 ± 0.001 |
| all  iid p=0.3 tau=0 | 5 | 1.847 ± 0.423 | 4.913 ± 3.293 | 0.429 ± 0.004 |
| all  iid p=0.3 tau=1 | 5 | 1.106 ± 0.388 | 7.823 ± 2.603 | 0.428 ± 0.004 |
| all  iid p=0.3 tau=2 | 5 | 1.627 ± 0.698 | 6.571 ± 3.833 | 0.429 ± 0.004 |
| all  iid p=0.3 tau=4 | 5 | 1.898 ± 0.522 | 5.364 ± 2.722 | 0.430 ± 0.001 |
| aoi   ge p=0.3 tau=0 | 5 | 0.736 ± 0.231 | 15.983 ± 2.087 | 5.348 ± 0.075 |
| aoi   ge p=0.3 tau=1 | 5 | 0.186 ± 0.053 | 1.756 ± 0.563 | 5.351 ± 0.099 |
| aoi   ge p=0.3 tau=2 | 5 | 0.311 ± 0.133 | 3.769 ± 0.965 | 5.399 ± 0.111 |
| aoi   ge p=0.3 tau=4 | 5 | 0.398 ± 0.134 | 10.782 ± 1.561 | 5.408 ± 0.054 |
| aoi none p=0.0 tau=0 | 5 | 1.507 ± 0.462 | 10.389 ± 2.859 | 1.500 ± 0.001 |
| aoi none p=0.0 tau=1 | 5 | 0.100 ± 0.086 | 3.703 ± 1.360 | 1.501 ± 0.002 |
| aoi none p=0.0 tau=2 | 5 | 0.322 ± 0.263 | 2.639 ± 1.342 | 1.501 ± 0.003 |
| aoi none p=0.0 tau=4 | 5 | 1.507 ± 0.462 | 10.389 ± 2.859 | 1.500 ± 0.001 |

### map = warehouse

| config | n | throughput | blocked_per_step | mean_aoi_near |
|---|---|---|---|---|
| all   ge p=0.1 tau=0 | 5 | 0.898 ± 0.176 | 10.767 ± 1.973 | 2.088 ± 0.280 |
| all   ge p=0.1 tau=1 | 5 | 0.537 ± 0.173 | 10.607 ± 1.875 | 2.197 ± 0.197 |
| all   ge p=0.1 tau=2 | 5 | 0.492 ± 0.110 | 11.936 ± 1.554 | 2.003 ± 0.104 |
| all   ge p=0.1 tau=4 | 5 | 0.481 ± 0.125 | 11.842 ± 0.621 | 2.133 ± 0.288 |
| all   ge p=0.3 tau=0 | 5 | 0.418 ± 0.056 | 16.374 ± 1.300 | 5.956 ± 0.118 |
| all   ge p=0.3 tau=1 | 5 | 0.270 ± 0.040 | 9.099 ± 0.675 | 6.246 ± 0.391 |
| all   ge p=0.3 tau=2 | 5 | 0.231 ± 0.042 | 9.182 ± 0.868 | 6.033 ± 0.371 |
| all   ge p=0.3 tau=4 | 5 | 0.248 ± 0.043 | 9.915 ± 0.780 | 6.045 ± 0.176 |
| all  iid p=0.1 tau=0 | 5 | 1.610 ± 0.060 | 1.679 ± 0.425 | 0.111 ± 0.001 |
| all  iid p=0.1 tau=1 | 5 | 1.346 ± 0.132 | 4.354 ± 0.995 | 0.111 ± 0.002 |
| all  iid p=0.1 tau=2 | 5 | 1.580 ± 0.102 | 2.130 ± 0.142 | 0.111 ± 0.002 |
| all  iid p=0.1 tau=4 | 5 | 1.587 ± 0.076 | 1.786 ± 0.509 | 0.111 ± 0.002 |
| all  iid p=0.3 tau=0 | 5 | 1.353 ± 0.133 | 5.087 ± 1.195 | 0.430 ± 0.004 |
| all  iid p=0.3 tau=1 | 5 | 0.550 ± 0.096 | 6.412 ± 1.563 | 0.426 ± 0.004 |
| all  iid p=0.3 tau=2 | 5 | 1.170 ± 0.139 | 6.555 ± 0.709 | 0.427 ± 0.005 |
| all  iid p=0.3 tau=4 | 5 | 1.387 ± 0.175 | 5.061 ± 1.134 | 0.432 ± 0.004 |
| aoi   ge p=0.3 tau=0 | 5 | 0.559 ± 0.102 | 16.670 ± 1.046 | 5.395 ± 0.121 |
| aoi   ge p=0.3 tau=1 | 5 | 0.117 ± 0.052 | 1.569 ± 0.650 | 5.309 ± 0.167 |
| aoi   ge p=0.3 tau=2 | 5 | 0.179 ± 0.048 | 2.290 ± 0.462 | 5.431 ± 0.063 |
| aoi   ge p=0.3 tau=4 | 5 | 0.285 ± 0.106 | 7.519 ± 0.470 | 5.397 ± 0.105 |
| aoi none p=0.0 tau=0 | 5 | 1.117 ± 0.196 | 9.394 ± 2.029 | 1.502 ± 0.002 |
| aoi none p=0.0 tau=1 | 5 | 0.039 ± 0.018 | 3.509 ± 0.840 | 1.498 ± 0.003 |
| aoi none p=0.0 tau=2 | 5 | 0.182 ± 0.069 | 3.070 ± 0.379 | 1.500 ± 0.002 |
| aoi none p=0.0 tau=4 | 5 | 1.117 ± 0.196 | 9.394 ± 2.029 | 1.502 ± 0.002 |

