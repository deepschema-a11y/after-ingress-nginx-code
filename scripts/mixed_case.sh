# mixed_case.sh
awk '{print $7}' access.log | cut -d'?' -f1 | grep -E '[A-Z]' | sort | uniq -c | sort -rn | head -20
