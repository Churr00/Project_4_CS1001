import data


def population_total(counties: list[data.CountyDemographics]) -> int:
    # Purpose: Computes the total 2014 population of the supplied counties.
    # Input: counties is a list of CountyDemographics objects.
    # Output: The total 2014 population as an integer.
    total = 0

    for county in counties:
        total += county.population["2014 Population"]

    return total
def filter_by_state(
        counties: list[data.CountyDemographics],
        state: str) -> list[data.CountyDemographics]:
    # Purpose: Returns the counties that are in a specified state.
    # Input: counties is a list of county objects; state is a two-letter state code.
    # Output: A list containing only counties whose state matches state.
    result = []

    for county in counties:
        if county.state == state:
            result.append(county)

    return result
def population_by_education(
        counties: list[data.CountyDemographics],
        key: str) -> float:
    # Purpose: Estimates the 2014 population in an education category.
    # Input: counties is a list of county objects; key is an education category.
    # Output: The estimated total population in that category.
    total = 0

    for county in counties:
        if key in county.education:
            total += county.population["2014 Population"] * county.education[key] / 100

    return total
def population_by_ethnicity(
        counties: list[data.CountyDemographics],
        key: str) -> float:
    # Purpose: Estimates the 2014 population in an ethnicity category.
    # Input: counties is a list of county objects; key is an ethnicity category.
    # Output: The estimated total population in that category.
    total = 0

    for county in counties:
        if key in county.ethnicities:
            total += county.population["2014 Population"] * county.ethnicities[key] / 100

    return total
def population_below_poverty_level(
        counties: list[data.CountyDemographics]) -> float:
    # Purpose: Estimates the 2014 population below the poverty level.
    # Input: counties is a list of county objects.
    # Output: The estimated total population below the poverty level.
    total = 0

    for county in counties:
        total += (county.population["2014 Population"]
                  * county.income["Persons Below Poverty Level"] / 100)

    return total
def percent_by_education(
        counties: list[data.CountyDemographics],
        key: str) -> float:
    # Purpose: Calculates the overall percentage for an education category.
    # Input: counties is a list of county objects; key is an education category.
    # Output: The overall percentage in that category.
    total_population = population_total(counties)

    if total_population == 0:
        return 0

    return 100 * population_by_education(counties, key) / total_population
def percent_by_ethnicity(
        counties: list[data.CountyDemographics],
        key: str) -> float:
    # Purpose: Calculates the overall percentage for an ethnicity category.
    # Input: counties is a list of county objects; key is an ethnicity category.
    # Output: The overall percentage in that category.
    total_population = population_total(counties)

    if total_population == 0:
        return 0

    return 100 * population_by_ethnicity(counties, key) / total_population
def percent_below_poverty_level(
        counties: list[data.CountyDemographics]) -> float:
    # Purpose: Calculates the overall percentage below the poverty level.
    # Input: counties is a list of county objects.
    # Output: The overall percentage below the poverty level.
    total_population = population_total(counties)

    if total_population == 0:
        return 0

    return 100 * population_below_poverty_level(counties) / total_population
def education_greater_than(
        counties: list[data.CountyDemographics],
        key: str,
        threshold: float) -> list[data.CountyDemographics]:
    # Purpose: Finds counties above an education-percentage threshold.
    # Input: counties is a list of counties, key is an education category,
    # and threshold is a percentage.
    # Output: A list of counties with a value strictly greater than threshold.
    result = []

    for county in counties:
        if key in county.education and county.education[key] > threshold:
            result.append(county)

    return result
def education_less_than(
        counties: list[data.CountyDemographics],
        key: str,
        threshold: float) -> list[data.CountyDemographics]:
    # Purpose: Finds counties below an education-percentage threshold.
    # Input: counties is a list of counties, key is an education category,
    # and threshold is a percentage.
    # Output: A list of counties with a value strictly less than threshold.
    result = []

    for county in counties:
        if key in county.education and county.education[key] < threshold:
            result.append(county)

    return result

def ethnicity_greater_than(
        counties: list[data.CountyDemographics],
        key: str,
        threshold: float) -> list[data.CountyDemographics]:
    # Purpose: Finds counties above an ethnicity-percentage threshold.
    # Input: counties is a list of counties, key is an ethnicity category,
    # and threshold is a percentage.
    # Output: A list of counties with a value strictly greater than threshold.
    result = []

    for county in counties:
        if key in county.ethnicities and county.ethnicities[key] > threshold:
            result.append(county)

    return result
def ethnicity_less_than(
        counties: list[data.CountyDemographics],
        key: str,
        threshold: float) -> list[data.CountyDemographics]:
    # Purpose: Finds counties below an ethnicity-percentage threshold.
    # Input: counties is a list of counties, key is an ethnicity category,
    # and threshold is a percentage.
    # Output: A list of counties with a value strictly less than threshold.
    result = []

    for county in counties:
        if key in county.ethnicities and county.ethnicities[key] < threshold:
            result.append(county)

    return result
def below_poverty_level_greater_than(
        counties: list[data.CountyDemographics],
        threshold: float) -> list[data.CountyDemographics]:
    # Purpose: Finds counties above a poverty-level percentage threshold.
    # Input: counties is a list of counties and threshold is a percentage.
    # Output: A list of counties strictly above the poverty-level threshold.
    result = []

    for county in counties:
        if county.income["Persons Below Poverty Level"] > threshold:
            result.append(county)

    return result
def below_poverty_level_less_than(
        counties: list[data.CountyDemographics],
        threshold: float) -> list[data.CountyDemographics]:
    # Purpose: Finds counties below a poverty-level percentage threshold.
    # Input: counties is a list of counties and threshold is a percentage.
    # Output: A list of counties strictly below the poverty-level threshold.
    result = []

    for county in counties:
        if county.income["Persons Below Poverty Level"] < threshold:
            result.append(county)

    return result