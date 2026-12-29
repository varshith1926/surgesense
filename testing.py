from Backend.services.provider_api import ProviderError, serp_search


def get_route_info(start, end):
    params = {
        "engine": "google_maps_directions",
        "start_addr": start,
        "end_addr": end,
        "hl": "en",
    }

    data = serp_search(**params)

    if "directions" in data:
        route = data["directions"][0]

        print("\n--- ROUTE INFO ---")
        print("Distance:", route.get("formatted_distance"))
        print("Duration:", route.get("formatted_duration"))
        print("Typical Duration Range:", route.get("typical_duration_range"))
        print("Via:", route.get("via"))

        print("\nExtensions:")
        for ext in route.get("extensions", []):
            print("-", ext)

    else:
        print("Error / No route found")


if __name__ == "__main__":
    try:
        get_route_info(input("Enter pickup: "), input("Enter drop: "))
    except ProviderError as exc:
        raise SystemExit(str(exc)) from None
