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

**1.3**
7 map units get no value and 41 data rows find no map unit (2023 data, 169 of 177 units matched).

The units with no value, excluding Antarctica, are:

French Southern and Antarctic Lands
Kosovo
Lesotho
Northern Cyprus
Somaliland
Ukraine
Western Sahara

France and Norway drop out because ISO_A3 lists their code as -99, which just means "missing." ISO_A3_EH has the proper codes, FRA and NOR, so they match. Most of the data rows left without a map unit are small islands or city-states, like Singapore and Malta. At 1:110m scale, the map is too simplified to show them. French Guiana is a different case, since it's drawn as part of France.

**1.4** Angola's 2023 solar share is 2.48%. It has a map unit.

**1.5**
see the figures folder.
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
see the figures folder.
**2.3**
A choropleth should use Equal Earth.When a map shades whole countries, the bigger shapes naturally catch your eye. Web Mercator stretches places far from the equator, so their values seem to matter more than they should. Equal Earth keeps areas in proportion, so each colour takes up a fair share of space based on land size. Land size still tells you nothing about how much electricity a country produces, though. (Europe here includes all of Russia.)

## Question 3: Mapping change

**3.1**

* Countries on the map with a change: 169
* Countries with a fall: 1 (Slovakia, about −0.004 points)
* Largest increase: Palestine, 40.0 points
* Angola: 0.12% to 2.48%, a change of +2.35 points

**3.2**
Sequential palette.


**3.3**
I chose a sequential palette because the change is essentially one-directional: of 169 mapped countries, 148 rose, 20 were unchanged and only 1 fell (Slovakia). A diverging palette centred on zero, scaled to the data's limits as in the script, would have given half its colours to that tiny fall. Slovakia would appear deep red, suggesting a dramatic decline, while all the increases would be squeezed into the blue half.
## Bonus: Dorling cartogram
The Question 1 map sizes countries by land, so it hides how many people live behind each colour. The cartogram shows that India (1.44 billion, 6%) and China (1.41 billion, 6.2%) dominate, with modest solar shares. Populous Nigeria (0.3%) and Indonesia (0.2%) barely use solar, while Russia (0.2%) shrinks sharply. Many of the darkest, high-share countries are small circles, so high solar shares are less representative of where most people live.
