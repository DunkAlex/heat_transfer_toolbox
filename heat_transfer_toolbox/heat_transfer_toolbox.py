# example for modules: import options
import csv
import pandas as pd
import matplotlib.pyplot as plt
import math
from tabulate import tabulate

# example for mathematical constants
pi = math.pi

# example for classes and objects; object-oriented programming
class PropertyTable:
        
    # example for lists (zero-based elements, flexible element type)
    value_names = ["rho", "cp", "mu", "nu", "k", "alpha", "Pr", "beta", "g*beta*rho2/mu2"] # property name headers from tables

    # example for functions: code abstraction, syntax, calls, return
    # example for arguments: required
    def __init__(self, material, units):
        # example for assignment statements
        self.material = material
        self.units = units
        self.property_table = []
        # example for string operators (+)
        self.document = material.lower() + '_' + units.lower() + '.csv'

        self.load_table()

        # example for comparison operators (==)
        # example for decision making (if, elif, else)
        if self.units == 'si':
            # example for list functions/methods (append(), max(), min(), ...) / pop as list method usage
            self.value_names.pop(-2)

    def load_table(self):

        # example for file I/O (open(), close(), read(), write(), modes)
        with open(self.document, 'r') as table: # Open csv file containing physical properties of water
            data = csv.reader(table)
            
            # example for type conversion (list())
            rows = list(data) # Extract data as a list

            # example for tuples (≈ read-only lists)
            # example for type conversion (int(), float(), str(), tuple(), list())
            exponents = tuple(float(x) for x in rows[0]) # Extract scaling exponents

            # example for loops (while, for)
            # example for list operators (+, *, [], [i:], in, ...)
            for row in rows[1:]: # Access each row of data
                new_row = []
                # example for functions/methods (len(), split(), isalpha(), isdigit(), strip(),...) / enumerate
                for i, column in enumerate(row): # Access each element in row
                    # example for arithmetic operators (+, -, *, /, **)
                    value = float(column) * exponents[i] # Multiply value by corresponding exponent for that column
                    new_row.append(value) # Build each row of table
                self.property_table.append(new_row) # Stack rows together


    def at_temp(self, T_in):
        
        Tmin = self.property_table[0][0] # Set boundary values
        Tmax = self.property_table[-1][0] # based on table temperatures

        # Evaluate Boundaries
        if T_in < Tmin:
            T_in = Tmin
        elif T_in > Tmax:
            T_in = Tmax

        # Find adjacent temperatures
        # example for functions (len)
        for i in range(len(self.property_table)-1):

            T1 = self.property_table[i][0]
            T2 = self.property_table[i+1][0]

            # example for comparison operators (==,!=,<,>,<=,>=)
            if T1 <= T_in <= T2:

                # example for operator precedence (or use brackets)
                frac = (T_in - T1)/(T2 - T1) # Linear interpolation fraction value

                result = []

                # Interpolate each property column
                for j in range(1, len(self.property_table[0])):

                    y1 = self.property_table[i][j] # Lower value
                    y2 = self.property_table[i+1][j] # Upper value

                    y = y1 + frac*(y2 - y1)

                    result.append(y)

                # example for dictionaries (keys, values)
                values = dict(zip(self.value_names, result))

                return values

    def print_table(self):
        # Output Table to terminal
        headers = ["T"] + list(self.value_names)
        print(tabulate(self.property_table, headers=headers, tablefmt="fancy_grid"))

class Units:
    # Define unit systems
    si = {
        "temp": "K",
        "length": "m",
        "velocity": "m/s",
        "k": "W/m*K",
        "rho": "kg/m^3",
        "cp": "J/kg*K",
        "mu": "Pa*s",
        "nu": "m^2/s",
        "alpha": "m^2/s",
        "beta": "1/K",
        "h": "W/m^2*K",
        "q": "W",
        "q_gen": "W/m^3"
    }

    us = {
        "temp": "°F",
        "length": "ft",
        "velocity": "ft/s",
        "k": "Btu/hr*ft*F",
        "rho": "lbm/ft^3",
        "cp": "Btu/lbm*F",
        "mu": "lbm/ft*s",
        "nu": "ft^2/s",
        "alpha": "ft^2/s",
        "beta": "1/F",
        "h": "Btu/hr*ft^2*F",
        "q": "Btu/hr",
        "q_gen": "Btu/hr*ft^3"
    }

    def __init__(self, unit_system):

        # example for string functions/methods (len(), split(), isalpha(), isdigit(), strip(),...)
        unit_system = unit_system.lower()

        self.system = unit_system
        # assign/check proper unit system entered
        if unit_system == "si":
            self.units = Units.si
        elif unit_system == "us":
            self.units = Units.us
        else:
            raise ValueError("Unit system must be 'si' or 'us'")

    def __getattr__(self, name):
        return self.units[name]
    

def get_float(prompt):
    # get floating point numbers
    while True:
        # example for exception handling, assertions
        try:
            return(float(input(prompt)))
        except ValueError:
            print('Invalid Input. Please enter a number.')

def get_int(prompt):
    # get integer values
    while True:
        try:
            return(int(input(prompt)))
        except ValueError:
            print('Invalid input. Please enter an integer')

def main():
    print("Welcome to Heat Transfer Toolbox!")
    print('')
    print("Select an option by its number below:")
    print("1. 1D Conduction Through Solid")
    print("2. Convection with Internal Heat Generation")
    print("3. Get Table")
    print("4. Interpolate Table Values")
    # example for comments (i.e., #)
    # ADD MORE OPTIONS LATER

    # example for loops (while, for – infinite loop possible)
    # waits for option, if not one shown then it prompts for a new answer
    while True:
        option = get_int('Enter Number: ')

        if option == 1:
            solid_conduction_menu()
            return False

        elif option == 2:
            convection_internal_heat_menu()
            return False
        
        elif option == 3:
            get_table()
            return False

        elif option == 4:
            get_values_at_T()
            return False
        
        else:
            print("Invalid option. Please enter a value shown on list.")


def get_values_at_T():
    # output a single table row, interpolating to a given temperature

    # example for strings: addressing like a list, string operations (i.e., +, *)
    material = input('For what material would you like a table?: ')
    units = Units(input('What units do you want (us/si)?: '))
    T = get_float('What temperature would you like values at (' + units.temp + ')?: ')

    table = PropertyTable(material, units.system)
    values = table.at_temp(T)


    headers = [units.temp] + list(table.value_names)

    # table_units = []
    # for item in headers:
    #     table_units.append(units.item)


    # example for list operators (+, *, [], [i:], in, ...)
    row = [T] + [values[name] for name in table.value_names]
    print('Values for ' + str(material) + ' in ' + str(units.system) + ' units at ' + str(T) + ' ' + units.temp + ':')

    print(tabulate([row], headers=headers, tablefmt="fancy_grid"))


def get_table():
    material = input('For what material would you like a table?: ')
    units = input('What units do you want? (us/si): ')

    table = PropertyTable(material, units)
    print('Table for ' + str(material) + ' in ' + str(units) + ' units:')
    table.print_table()

    
def solid_conduction_menu():
    print('Please select problem type: ')
    print('1. Series Conduction')
    print('2. Conduction along rod')

    while True:
        option = get_int('Enter Number: ')

        if option == 1:
            series_conduction()
            return False

        elif option == 2:
            print('To be added :(')
            return False

        else:
            print("Invalid option. Please enter a value shown on list.")


def series_conduction():
    # Computes boundary temperatures for layered materials with given outermost temperatures

    units = Units(input('Unit system for this problem (us/si): '))
    layers = get_int('How many layers are there?: ')
    A = get_float('What is the cross-sectional area (' + units.length + '^2)?: ')

    widths = []
    k_vals = []
    # get each layer's width and k value
    for i in range(layers):
        widths.append(get_float('What is the width of layer ' + str(i+1) + ' (' + units.length + '): '))
        k_vals.append(get_float('The k value for layer ' + str(i+1) + ' (' + units.k + '): '))
        
    # get outside temperatures 
    T_0 = get_float('What is T_0 (' + str(units.temp) +'): ')
    T_end = get_float('What is T_end (' + str(units.temp) + '): ')

    # calculate thermal resistance for each layer
    R_list = []
    for x, k in zip(widths, k_vals):
        R = x/(k*A)
        R_list.append(R)
    
    # total heat transfer energy
    q = (T_0 - T_end) / sum(R_list)

    # calculate boundary temperatures and store
    T_vals = [T_0]
    x_vals = [0]
    for i in range(layers):
        T_i = T_vals[i] - R_list[i]*q
        T_vals.append(T_i)

        x_vals.append(x_vals[i] + widths[i])
    
    print('T_values = ' + str(T_vals))
    
    x_title = 'X (' + units.length + ')'
    T_title = 'T (' + units.temp + ')'

    # organize data and plot to file/show
    data = {'X': x_vals, 'T': T_vals}
    df = pd.DataFrame(data)
    graph = df.plot(x='X', y='T', title="Temperature vs. x Position")
    graph.set_xlabel(x_title)
    graph.set_ylabel(T_title)

    plt.grid(True)
    plt.savefig('series_conduction_graph')

    print('File saved as series_conduction_graph.png')



def convection_internal_heat_menu():
    print("Please select geometry:")
    print("1. Cylinder")
    print("2. Sphere")

    # select geometry - currently nonfunctional, later will change eqns used but same I/O
    while True:
        option = get_int('Enter Number: ')

        if option == 1:
            convection_internal_heat('cylinder')
            return False

        elif option == 2:
            convection_internal_heat('sphere')
            return False

        else:
            print("Invalid option. Please enter a value shown on list.")


def convection_internal_heat(geometry):
    """
    Solves convective heat transfer problem with internal heat generation.
    Natural convection, with surface temperature unknown - requires iterative solver.
    """

    units = Units(input('Units for this problem (us/si): '))

    layers = get_int('How many layers does the solid have: ')
    r0 = 0
    r_list = [r0]

    # get radius for each layer
    for i in range(layers):
        r_list.append(get_float('The outer radius for layer ' + str(i + 1) + " ("+ units.length + ")" + " is: "))
    
    # k does not impact current code, will later include option to graph temp vs. radius, similar to series conduction
    k_check = input("Is the thermal conductivity of each layer known (Y/N): ")
    k_check = k_check.upper()
    
    if k_check == 'Y':
        k_list = []
        for i in range(layers):
            k_list.append(get_float('The k value for layer ' + str(i + 1) + " ("+ units.k + ")" + ' is: '))
    else:
        print('work in progress')

    T_inf = get_float('T_inf ' + "("+ units.temp + ")" + ' is: ')
    q = get_float('The value for q ' "("+ units.q + ")" + ' is: ')
    ext_mat = input('The surrounding fluid material is: ') # limited by amount of tables added - currently air, water
    ext_mat = ext_mat.lower()

    # Start solver here
    
    converged = False

    D = 2 * r_list[-1]
    T_s = T_inf * 2

    fluid_prop = PropertyTable(ext_mat, units.system)

    # loops until convergence
    while converged == False:
        
        T_f = (T_s + T_inf)/2

        # initialize values
        values = fluid_prop.at_temp(T_f)
        beta = values['g*beta*rho2/mu2']
        Pr = values['Pr']
        k = values['k']

        # example for arithmetic operators (+, -, *, /, **)
        Gr = beta * (T_s - T_inf) * (D**3)
        Ra = Gr * Pr

        # solve by calculating nusselt number for cylinder in free convection
        Nu = (0.825 + (0.387 * Ra**(1/6)) / ((1 + (0.492/Pr)**(9/16))**(8/27)))**2
        h = (Nu * k)/D

        # temp update, feedback for iteration
        Ts_new = T_inf + q / (2 * pi * r_list[-1] * h)
        
        # tolerance check
        if abs(Ts_new - T_s) < .01:
            T_s = Ts_new
            print('This iteration has converged. The final values are: ')
            converged = True
        else:
            T_s = Ts_new

    print('T_surface = ' + str(T_s))
    print('h = ' + str(h))


main()