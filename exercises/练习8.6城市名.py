def city_country(city, country=None):
    if country:
        country = country.title()
        return f"{city.title()}, {country}"
    else:
        return f"{city.title()}"
    