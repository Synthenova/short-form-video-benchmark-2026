-- DuckDB starter query: find >= p90 view & >= p50 like-to-view outliers per platform and niche
WITH cell_stats AS (
    SELECT
        platform,
        niche,
        quantile_cont(views, 0.50) AS p50_views,
        quantile_cont(views, 0.90) AS p90_views,
        quantile_cont(like_to_view_pct, 0.50) AS p50_ltv
    FROM read_csv_auto('data/observations.csv')
    GROUP BY platform, niche
)
SELECT
    o.platform,
    o.niche,
    o.creator_handle,
    o.views,
    ROUND(o.views / c.p50_views, 1) AS median_multiplier,
    ROUND(o.like_to_view_pct, 2) AS like_to_view_pct,
    o.canonical_url
FROM read_csv_auto('data/observations.csv') o
JOIN cell_stats c
  ON o.platform = c.platform AND o.niche = c.niche
WHERE o.views >= c.p90_views
  AND o.like_to_view_pct >= c.p50_ltv
ORDER BY median_multiplier DESC
LIMIT 25;
