# Stop at the first failing command, so a failed build never gets committed
set -e

rm -r docs
make html
cp docs/_static/favicon.ico docs/favicon.ico
git add --all
git commit -m "update website"
git push origin main