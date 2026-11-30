import csv

def main():
    filename = "expenses.csv"

    expenses = read_expenses(filename)

    total = calculate_total(expenses)
    average = calculate_average(expenses)
    largest = find_largest_expense(expenses)

    display_summary(total, average, largest)

    # Exemplo de filtro
    food = filter_by_category(expenses, "alimentacao")
    print(f"\nDespesas com alimentacao: {len(food)}")
    print(f"Total com alimentacao: R$ {calculate_total(food):.2f}")

def read_expenses(filename):
    """Lê um arquivo csv e retorna uma lista de dicionários."""
    expenses = []
    with open(filename, "rt") as csv_file:
        reader = csv.DictReader(csv_file)
        for row in reader:
            expense = {
                "date": row["date"],
                "category": row["category"],
                "description": row["description"],
                "amount": float(row["amount"])
            }
            expenses.append(expense)
    return expenses

def calculate_total(expenses):
    """Recebe lista de despesas e retorna o total."""
    total = 0
    for expense in expenses:
        total += expense["amount"]
    return total

def calculate_average(expenses):
    """Recebe lista de despesas e retorna a média."""
    if len(expenses) == 0:
        return 0
    total = calculate_total(expenses)
    return total / len(expenses)

def find_largest_expense(expenses):
    """Recebe lista e retorna a maior despesa (dicionário)."""
    largest = expenses[0]
    for expense in expenses:
        if expense["amount"] > largest["amount"]:
            largest = expense
    return largest

def filter_by_category(expenses, category):
    """Recebe lista e categoria, retorna só despesas daquela categoria."""
    filtered = []
    for expense in expenses:
        if expense["category"].lower() == category.lower():
            filtered.append(expense)
    return filtered

def display_summary(total, average, largest):
    """Mostra os resultados na tela."""
    print(f"Total gasto: R$ {total:.2f}")
    print(f"Media das despesas: R$ {average:.2f}")
    print(f"Maior despesa: {largest['description']} - R$ {largest['amount']:.2f}")

if __name__ == "__main__":
    main()