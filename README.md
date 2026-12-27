# Retail & E-commerce Sales Analysis Project

A standalone GitHub Pages website presenting Emmanuel Kamaku's independent retail and e-commerce sales analysis case study.

## Publish / update on GitHub Pages
1. Extract the ZIP file.
2. In the existing `emmanuelkamaku.github.io` repository, replace the root `index.html`, `styles.css`, `script.js` and `README.md` with these versions.
3. Upload the complete `projects/market-analysis/` folder, including its `outputs/` subfolder. Allow GitHub to replace files with the same paths.
4. Commit changes to `main`. GitHub Pages is already configured to deploy from `main` and `/(root)`, so no settings change is needed.
5. Open `https://emmanuelkamaku.github.io/` and refresh after deployment.

This package intentionally contains only the retail/e-commerce sales analysis project. It does not feature the separate procurement or loan-tracking projects.

## Project transparency
All business records are synthetic. Raw extracts with deliberately introduced data-quality issues are preserved in the workbook alongside prepared analysis tabs. The Python workflow loads the prepared tables into SQLite, runs analytical queries, exports results and creates charts. See `projects/market-analysis/README.md` for methodology, reproducibility and limitations.
