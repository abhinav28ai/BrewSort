import requests

url = "https://formulae.brew.sh/api/formula.json"

try:
    response = requests.get(url, timeout=30)
    response.raise_for_status()

except requests.exceptions.Timeout:
    print("Error: API request timed out.")
    raise SystemExit(1)

except requests.exceptions.ConnectionError:
    print("Error: Could not connect to Homebrew API.")
    raise SystemExit(1)

except requests.exceptions.HTTPError as error:
    print("HTTP Error:", error)
    raise SystemExit(1)

except requests.exceptions.RequestException as error:
    print("Request Error:", error)
    raise SystemExit(1)

try:
    formulae = response.json()

    if not isinstance(formulae, list):
        raise ValueError("Unexpected API data format.")

except ValueError as error:
    print("Error: Could not read API response:", error)
    raise SystemExit(1)


print("Total Formulae:", len(formulae))


sorted_formulae = sorted(
    formulae,
    key=lambda package: package["name"].lower()
)

print("\nTOP 10 PACKAGES ALPHABETICALLY")

for index, package in enumerate(sorted_formulae[:10], start=1):
    print(index, package["name"])


print("\nAnalysis completed!")


dependency_rank = sorted(
    formulae,
    key=lambda package: len(package.get("dependencies") or []),
    reverse=True
)

print("\nTOP 10 PACKAGES BY DEPENDENCIES")

for package in dependency_rank[:10]:
    dependencies = package.get("dependencies") or []

    print(
        package["name"],
        "-",
        len(dependencies),
        "dependencies"
    )


reverse_sorted = sorted(
    formulae,
    key=lambda package: package["name"].lower(),
    reverse=True
)

print("\nTOP 10 PACKAGES IN REVERSE ALPHABETICAL ORDER")

for index, package in enumerate(reverse_sorted[:10], start=1):
    print(index, package["name"])


search_name = input("\nEnter package name to search: ").strip().lower()

matches = []

if not search_name:
    print("Please enter a package name.")

else:
    for package in formulae:
        package_name = package["name"].lower()

        if search_name in package_name:
            matches.append(package)

    if matches:
        print("\nPACKAGES FOUND:", len(matches))

        displayed_matches = matches[:20]

        for index, package in enumerate(displayed_matches, start=1):
            print(
                index,
                package["name"],
                "-",
                package.get("desc") or "No description available"
            )

        if len(matches) > 20:
            print("\nShowing only the first 20 results.")

        choice = input(
            "\nEnter result number to view details (or press Enter to skip): "
        ).strip()

        if choice == "":
            print("Skipping package details.")

        else:
            try:
                selected_index = int(choice)

                if selected_index < 1 or selected_index > len(displayed_matches):
                    print("Error: Selection is outside the available results.")

                else:
                    selected = displayed_matches[selected_index - 1]

                    print("\n========== PACKAGE DETAILS ==========")
                    print("Name:", selected.get("name", "Not available"))
                    print("Description:", selected.get("desc") or "Not available")

                    versions = selected.get("versions") or {}
                    print("Version:", versions.get("stable", "Not available"))

                    print("Homepage:", selected.get("homepage") or "Not available")

                    dependencies = selected.get("dependencies") or []

                    print("\nTotal Dependencies:", len(dependencies))

                    if dependencies:
                        print("Dependencies:", ", ".join(dependencies))
                    else:
                        print("No dependencies listed.")

            except ValueError:
                print("Error: Please enter a valid number.")


print("\nBrewSort analysis completed!")