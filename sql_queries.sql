
-- average temperature in citys
SELECT City , Temperature_Avg (°C) FROM  weather GROUP BY City ORDER BY Temperature_Avg (°C) DESC ;

-- Total rainfall in citys

SELECT City , SUN(Rainfall (mm)) AS total_rainfall FROM weather GROUP BY City ;

-- Hottest day

SELECT City , Date , Temperature_Max (°C) FROM weather ;

-- monthly temperature  tread

SELECT strftime('%m',Date) AS month_name , Temperature_Avg (°C) FROM weather GROUP BY month_name ;

-- AQI IN CITY

SELECT City , AQI FROM weather GROUP BY City ORDER BY AQI ASC ;
