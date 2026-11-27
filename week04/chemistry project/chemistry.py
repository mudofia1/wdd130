# Enhancement: Added input validation to handle invalid chemical formulas
# and incorrect or negative sample masses.



from formula import FormulaError, parse_formula
def make_periodic_table():
    """Create and return a dictionary of chemical elements."""
    periodic_table = {}

    periodic_table["Ac"] = ["Actinium", 227]
    periodic_table["Ag"] = ["Silver", 107.8682]
    periodic_table["Al"] = ["Aluminum", 26.9815386]
    periodic_table["Ar"] = ["Argon", 39.948]
    periodic_table["As"] = ["Arsenic", 74.9216]
    periodic_table["At"] = ["Astatine", 210]
    periodic_table["Au"] = ["Gold", 196.966569]
    periodic_table["B"] = ["Boron", 10.811]
    periodic_table["Ba"] = ["Barium", 137.327]
    periodic_table["Be"] = ["Beryllium", 9.012182]
    periodic_table["Bi"] = ["Bismuth", 208.9804]
    periodic_table["Br"] = ["Bromine", 79.904]
    periodic_table["C"] = ["Carbon", 12.0107]
    periodic_table["Ca"] = ["Calcium", 40.078]
    periodic_table["Cd"] = ["Cadmium", 112.411]
    periodic_table["Ce"] = ["Cerium", 140.116]
    periodic_table["Cl"] = ["Chlorine", 35.453]
    periodic_table["Co"] = ["Cobalt", 58.933195]
    periodic_table["Cr"] = ["Chromium", 51.9961]
    periodic_table["Cs"] = ["Cesium", 132.9054519]
    periodic_table["Cu"] = ["Copper", 63.546]
    periodic_table["Dy"] = ["Dysprosium", 162.5]
    periodic_table["Er"] = ["Erbium", 167.259]
    periodic_table["Eu"] = ["Europium", 151.964]
    periodic_table["F"] = ["Fluorine", 18.9984032]
    periodic_table["Fe"] = ["Iron", 55.845]
    periodic_table["Fr"] = ["Francium", 223]
    periodic_table["Ga"] = ["Gallium", 69.723]
    periodic_table["Gd"] = ["Gadolinium", 157.25]
    periodic_table["Ge"] = ["Germanium", 72.64]
    periodic_table["H"] = ["Hydrogen", 1.00794]
    periodic_table["He"] = ["Helium", 4.002602]
    periodic_table["Hf"] = ["Hafnium", 178.49]
    periodic_table["Hg"] = ["Mercury", 200.59]
    periodic_table["Ho"] = ["Holmium", 164.93032]
    periodic_table["I"] = ["Iodine", 126.90447]
    periodic_table["In"] = ["Indium", 114.818]
    periodic_table["Ir"] = ["Iridium", 192.217]
    periodic_table["K"] = ["Potassium", 39.0983]
    periodic_table["Kr"] = ["Krypton", 83.798]
    periodic_table["La"] = ["Lanthanum", 138.90547]
    periodic_table["Li"] = ["Lithium", 6.941]
    periodic_table["Lu"] = ["Lutetium", 174.9668]
    periodic_table["Mg"] = ["Magnesium", 24.305]
    periodic_table["Mn"] = ["Manganese", 54.938045]
    periodic_table["Mo"] = ["Molybdenum", 95.96]
    periodic_table["N"] = ["Nitrogen", 14.0067]
    periodic_table["Na"] = ["Sodium", 22.98976928]
    periodic_table["Nb"] = ["Niobium", 92.90638]
    periodic_table["Nd"] = ["Neodymium", 144.242]
    periodic_table["Ne"] = ["Neon", 20.1797]
    periodic_table["Ni"] = ["Nickel", 58.6934]
    periodic_table["Np"] = ["Neptunium", 237]
    periodic_table["O"] = ["Oxygen", 15.9994]
    periodic_table["Os"] = ["Osmium", 190.23]
    periodic_table["P"] = ["Phosphorus", 30.973762]
    periodic_table["Pa"] = ["Protactinium", 231.03588]
    periodic_table["Pb"] = ["Lead", 207.2]
    periodic_table["Pd"] = ["Palladium", 106.42]
    periodic_table["Pm"] = ["Promethium", 145]
    periodic_table["Po"] = ["Polonium", 209]
    periodic_table["Pr"] = ["Praseodymium", 140.90765]
    periodic_table["Pt"] = ["Platinum", 195.084]
    periodic_table["Pu"] = ["Plutonium", 244]
    periodic_table["Ra"] = ["Radium", 226]
    periodic_table["Rb"] = ["Rubidium", 85.4678]
    periodic_table["Re"] = ["Rhenium", 186.207]
    periodic_table["Rh"] = ["Rhodium", 102.9055]
    periodic_table["Rn"] = ["Radon", 222]
    periodic_table["Ru"] = ["Ruthenium", 101.07]
    periodic_table["S"] = ["Sulfur", 32.065]
    periodic_table["Sb"] = ["Antimony", 121.76]
    periodic_table["Sc"] = ["Scandium", 44.955912]
    periodic_table["Se"] = ["Selenium", 78.96]
    periodic_table["Si"] = ["Silicon", 28.0855]
    periodic_table["Sm"] = ["Samarium", 150.36]
    periodic_table["Sn"] = ["Tin", 118.71]
    periodic_table["Sr"] = ["Strontium", 87.62]
    periodic_table["Ta"] = ["Tantalum", 180.94788]
    periodic_table["Tb"] = ["Terbium", 158.92535]
    periodic_table["Tc"] = ["Technetium", 98]
    periodic_table["Te"] = ["Tellurium", 127.6]
    periodic_table["Th"] = ["Thorium", 232.03806]
    periodic_table["Ti"] = ["Titanium", 47.867]
    periodic_table["Tl"] = ["Thallium", 204.3833]
    periodic_table["Tm"] = ["Thulium", 168.93421]
    periodic_table["U"] = ["Uranium", 238.02891]
    periodic_table["V"] = ["Vanadium", 50.9415]
    periodic_table["W"] = ["Tungsten", 183.84]
    periodic_table["Xe"] = ["Xenon", 131.293]
    periodic_table["Y"] = ["Yttrium", 88.90585]
    periodic_table["Yb"] = ["Ytterbium", 173.054]
    periodic_table["Zn"] = ["Zinc", 65.38]
    periodic_table["Zr"] = ["Zirconium", 91.224]
    return periodic_table
def compute_molar_mass(symbol_quantity_list, periodic_table_dict):
    """Compute and return the molar mass of a molecule."""
    total_molar_mass = 0

    for item in symbol_quantity_list:
        symbol = item[0]
        quantity = item[1]
        atomic_mass = periodic_table_dict[symbol][1]
        total_molar_mass += atomic_mass * quantity

    return total_molar_mass



def main():
    """Get a formula and sample mass, then compute molar mass and moles."""

    try:
        molecular_formula = input("Enter the chemical formula: ")

        periodic_table = make_periodic_table()

        symbol_quantity_list = parse_formula(
            molecular_formula, periodic_table
        )

        sample_mass = float(input("Enter the mass in grams: "))

        if sample_mass <= 0:
            print("Error: Mass must be greater than zero.")
            return

        molar_mass = compute_molar_mass(
            symbol_quantity_list, periodic_table
        )

        number_of_moles = sample_mass / molar_mass

        print(f"{molar_mass:.5f} grams/mole")
        print(f"{number_of_moles:.5f} moles")

    except FormulaError:
        print("Error: Invalid chemical formula. Please try again.")

    except ValueError:
        print("Error: Please enter a valid number for the mass.")


if __name__ == "__main__":
    main()

