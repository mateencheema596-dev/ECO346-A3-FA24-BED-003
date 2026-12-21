# ECO346 Assignment 3: FA24-BED-003

Language: Python. Run from the repository root with `python code/a3.py`.
Packages: `pip install -r code/requirements.txt`

**Focus country:** N = 3, k = ((3 − 1) mod 217) + 1 = 3, so **Angola (AGO)**.

## Question 1: Joining data to a world map

**1.1** 210 countries remain.

**1.2**

|Key|Map units with a value (of 177)|
|-|-|
|ISO\_A3|167|
|ISO\_A3\_EH (best)|169|
|ADM0\_A3|167|

**1.3** Map units with no value (excluding Antarctica): French Southern and Antarctic Lands, Kosovo, Lesotho, Northern Cyprus, Somaliland, Ukraine, Western Sahara. Data rows with no map unit: 41.

ISO\_A3 codes France and Norway as -99, so neither matches the data; ISO\_A3\_EH holds their proper codes. Most unmatched rows are small islands, city-states or territories because the 1:110m map is highly generalised and leaves out polygons too small to draw at that scale.

**1.4** Angola's 2023 solar share is 2.48%. It has a map unit.

**1.5**

The colour scale is capped at 20%; darker-than-scale values are shown by the arrow.

## Question 2: Projections

**2.1** Share of total area, excluding Antarctica

|Continent|Web Mercator (%)|Equal Earth (%)|
|-|-|-|
|Asia|14.4|23.1|
|Africa|10.2|22.2|
|North America|34.6|18.1|
|Europe|31.1|17.1|
|South America|6.4|13.2|
|Oceania|3.3|6.3|
|Seven seas (open ocean)|0.0|0.0|

**2.2**

**2.3** A choropleth should use Equal Earth. Readers judge a colour's importance by the area it covers. Web Mercator gives Europe 31.1% of land and Africa only 10.2%, making Europe look three times as large. Equal Earth gives Africa 22.2% and Europe 17.1%, so Africa is correctly the larger. Mercator inflates high latitudes, which would exaggerate the visual weight of northern countries' solar shares.

## Question 3: Mapping change

**3.1**

* Countries on the map with a change: 169
* Countries with a fall: 1 (Slovakia, about −0.004 points)
* Largest increase: Palestine, 40.0 points
* Angola: 0.12% to 2.48%, a change of +2.35 points

**3.2** Sequential palette.



**3.3** Of 169 countries, 148 rose, 20 were unchanged and only one fell, by a negligible amount. The data effectively run in one direction, so a sequential palette shows the size of increases. A diverging palette would spend half its colours on falls that barely exist, compressing the differences among rising countries and suggesting a two-sided pattern.

## Bonus: Dorling cartogram

The cartogram shows how many people live under each solar share. India, China and Pakistan become prominent, while large, sparsely populated Russia, Canada and Australia shrink. Small, crowded European countries become easier to see. The area-based map lets land size, not population, dominate the impression.

Note: circles cover map units with 2023 WDI population (Taiwan and the Falkland Islands have none). Gray circles have no solar data.

