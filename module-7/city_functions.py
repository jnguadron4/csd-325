# Name: Jonathan Guadron
# Date: November 29, 2026
# Assignment: Module 7 - Test Cases
# Purpose: Return a formatted city and country string.


def city_country(city, country, population=None, language=None):
    """Return the city and country with optional population and language."""
    result = f"{city.title()}, {country.title()}"

    if population is not None:
        result += f" - population {population}"

    if language is not None:
        result += f", {language.title()}"

    return result


if __name__ == "__main__":
    print(city_country("santiago", "chile"))
    print(city_country("santiago", "chile", 5000000))
    print(city_country("santiago", "chile", 5000000, "spanish"))