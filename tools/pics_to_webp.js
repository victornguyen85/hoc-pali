// Đổi các hình SVG do make_pics.py sinh ra thành WebP 176px: nhẹ hơn và điện thoại vẽ nhanh hơn.
// node tools/pics_to_webp.js /tmp/pics-svg.json data/pics.json
const fs = require('fs');
const { chromium } = require('playwright');
(async () => {
  const [src, out] = process.argv.slice(2);
  const { svg, ...rest } = JSON.parse(fs.readFileSync(src, 'utf8'));
  const browser = await chromium.launch(), page = await browser.newPage(), img = {};
  for (const [id, s] of Object.entries(svg)) {
    img[id] = await page.evaluate(async s => {
      const S = 176, im = new Image(); im.width = im.height = S;
      im.src = URL.createObjectURL(new Blob([s], { type: 'image/svg+xml' })); await im.decode();
      const c = document.createElement('canvas'); c.width = c.height = S; c.getContext('2d').drawImage(im, 0, 0, S, S);
      return c.toDataURL('image/webp', .82);
    }, s.replace('<svg ', '<svg width="176" height="176" '));
  }
  await browser.close();
  fs.writeFileSync(out, JSON.stringify({ ...rest, img }));
})();
