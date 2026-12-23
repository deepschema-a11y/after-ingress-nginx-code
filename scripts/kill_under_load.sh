# kill_under_load.sh
kubectl -n edge get pods -o name | head -1 | xargs kubectl -n edge delete
kubectl -n edge get pods -w
