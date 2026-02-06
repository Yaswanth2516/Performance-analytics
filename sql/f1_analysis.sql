-- Top drivers by total points
SELECT
    driver_first_name || ' ' || driver_last_name AS driver,
    SUM(points) AS total_points
FROM f1_cleaned_data
GROUP BY driver
ORDER BY total_points DESC
LIMIT 10;

-- Most successful constructors
SELECT
    constructor,
    COUNT(position) AS wins
FROM f1_cleaned_data
WHERE position = 1
GROUP BY constructor
ORDER BY wins DESC;

-- Race-winning trends by season
SELECT
    season,
    COUNT(position) AS total_wins
FROM f1_cleaned_data
WHERE position = 1
GROUP BY season
ORDER BY season;