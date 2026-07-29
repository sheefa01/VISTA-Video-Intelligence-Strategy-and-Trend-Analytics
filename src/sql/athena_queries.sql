-- Top 10 Channels by Total Views
SELECT channel_title, SUM(total_views) as all_views
FROM vista_gold.channel_metrics
GROUP BY channel_title
ORDER BY all_views DESC
LIMIT 10;

-- Engagement Rate Analysis (Likes vs Views)
SELECT channel_title, 
       total_views, 
       total_likes, 
       (CAST(total_likes AS DOUBLE) / total_views) * 100 AS engagement_rate
FROM vista_gold.channel_metrics
WHERE total_views > 1000000
ORDER BY engagement_rate DESC;

-- Most Popular Categories
SELECT category_id, COUNT(total_trending_videos) as trending_count
FROM vista_gold.channel_metrics
GROUP BY category_id
ORDER BY trending_count DESC;
