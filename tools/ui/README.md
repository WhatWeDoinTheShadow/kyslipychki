# Скрипт інтерфейсу
Бібліотеки: img-comparison-slider (було/стало), PhotoSwipe 5 (картини крупним планом), Lucide (іконки, лежать у tools/chrome.py). Усе лежить на нашому сервері, без сторонніх CDN.

Збірка в окремій теці:
    npm i photoswipe img-comparison-slider esbuild
    NODE_PATH=./node_modules npx esbuild <репо>/tools/ui/site.js --bundle --splitting --format=esm --minify --target=es2020 --entry-names=[name] --chunk-names=pswp-[hash] --outdir=<репо>/assets/ui
Після збірки прибрати старі pswp-*.js.
