import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()
password = os.getenv("DB_PASSWORD")
mydb = mysql.connector.connect(host = "localhost", user = "root",
                                password = password, database = "inventory_db" )
if mydb.is_connected():
    print("Database connected successfully!")

cursor = mydb.cursor()

def add_product():
    while True:
        while True:
            name = input("Enter product name: ").strip()
            if name == "":
                print("Name cannot be empty!")
                continue
            else:
                break
        while True:
            category = input("Enter category: ")
            if category == "":
                print("Category cannot be empty!")
                continue
            if not all(part.replace("&", "").replace("-", "").isalpha() for part in category.split()):
                print("Invalid category!")
                continue
            else:
                break
        while True:
            try:
                price = float(input("Enter price: "))
            except ValueError:
                print("Enter numbers only!")
                continue
            if price<=0:
                print("Enter a valid number!")
            else:
                break
        while True:
            try:
                quantity = int(input("Enter quantity: "))
            except ValueError:
                print("Enter numbers only!")
                continue
            if quantity<0:
                print("Enter a valid number!")
            else:
                break
        sql = "INSERT INTO products(product_name, category, price, quantity) VALUES (%s, %s, %s, %s)"
        values = (name, category, price, quantity)
        cursor.execute(sql, values)
        mydb.commit()
        print("Product added successfully!")
        choice = input("Add another student? (yes/no): ")
        if choice.lower() != "yes":
            break
    
def display_products():
    sql = "SELECT * FROM products "
    cursor.execute(sql)
    result =cursor.fetchall()
    if result:
        for row in result:
            print(row)
    else:
        print("No records found!")

def search_product():
    while True:
        print("1. Search by product ID")
        print("2. Search by product Name")
        try:
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Enter numbers only!")
            continue
        if choice == 1:
            try:
                product_id = int(input("Enter product product_id: "))
            except ValueError:
                print("Enters numbers only!")
                continue
            if product_id<=0:
                print("Product ID must be greater than 0")
                continue
            sql = "SELECT * FROM products WHERE product_id = %s"
            value = (product_id,)
            cursor.execute(sql, value)
            result = cursor.fetchone()
            if result:
                print(result)
            else:
                print("Product not found!")
                break
        elif choice == 2:
            while True:
                name = input("Enter product name: ").strip()
                if name.strip() == "":
                    print("Name cannot be empty!")
                    continue
                else:
                    break
            sql = "SELECT * FROM products WHERE product_name = %s"
            value = (name,)
            cursor.execute(sql, value)
            result = cursor.fetchone()
            if result:
                print(result)
            else:
                print("Product not found!")
                break
        else:
            print("Invalid choice!")

def update_product():
    while True:
        try:
            product_id = int(input("Enter product ID: "))
        except ValueError:
            print("Enter numbers only!")
            continue
        if product_id <=0:
            print("Enter a valid product ID!")
            continue
        sql = "SELECT * FROM products WHERE product_id = %s"
        value = (product_id,)
        cursor.execute(sql, value)
        result = cursor.fetchone()
        if not result:
            print("No product found!")
            break
        print("What you want to update?")
        print("1. Update Name")
        print("2. Update Category")
        print("3. Update Price")
        print("4. Update Quantity")
        print("5. Update All Details")
        while True:
            try: 
                choice = int(input("Enter your choice: "))
            except ValueError:
                print("Enter numbers only!")
                continue
            if choice not in [1,2,3,4,5]:
                print("Invalid choice")
                return
            updates = {}
            if choice == 1 or choice == 5:
                while True:
                    new_name = input("Enter new_name: ").strip()
                    if new_name == "":
                        print("Name cannot be empty")
                        continue
                    updates["product_name"]= new_name
                    break
            if choice ==2 or choice == 5:
                while True:
                    new_category = input("Enter new_category: ")
                    if new_category == "":
                        print("Category cannot be empty")
                        continue
                    updates["category"]= new_category
                    break
            if choice ==3 or choice == 5:
                while True:
                    try:
                        new_price = float(input("Enter new_price: "))
                    except ValueError:
                        print("Enter numbers only!")
                        continue
                    if new_price <=0:
                        print("Enter a valid number")
                        continue
                    updates["price"]= new_price
                    break
            if choice ==4 or choice == 5:
                while True:
                    try:
                        updated_quantity = int(input("Enter updated_quantity: "))
                    except ValueError:
                        print("Enter a valid number!")
                        continue
                    if updated_quantity <0:
                        print("Quantity cannot be negative!")
                        continue
                    updates["quantity"] = updated_quantity
                    break
            set_clause = ",".join(f"{column} = %s" for column in updates)
            sql = f"UPDATE products SET {set_clause} WHERE product_id = %s "
            values = tuple(updates.values())+ (product_id,)
            cursor.execute(sql, values)
            mydb.commit()
            print("Product updated successfully!")
            break

def delete_product():
    while True:
        try:
            product_id = int(input("Enter product ID: "))
        except ValueError:
            print("Please enter valid id!")
            continue
        if product_id <=0:
            print("Enter valid number!")
            continue
        sql = "SELECT * FROM products WHERE product_id = %s"
        value = (product_id,)
        cursor.execute(sql, value)
        result = cursor.fetchone()
        if not result:
            print("Product not found!")
            return
        confirm = input("Are you sure to delete this record!('yes' or 'no'): ").lower().strip()
        if confirm == "yes":
            sql = "DELETE FROM products WHERE product_id = %s"
            cursor.execute(sql, value)
            mydb.commit()
            print("Product deleted successfully!")
        elif confirm == "no":
            print("Deletion canceled!")
            return
        else:
            print("Invalid choice!")
        
def low_stock_alert():
    sql = "SELECT * FROM products WHERE quantity <5;"
    cursor.execute(sql)
    result = cursor.fetchall()
    if result:
        print("\nLOW STOCK PRODUCTS")
        for row in result:
            print(row)
    else:
        print("No low stock products found")

def sort_products():
    while True:
        print("1. Sorting by Product_name: ")
        print("2. Sorting by Price (Low to High)")
        print("3. Sorting by Price (High to Low)")
        try: 
            choice = int(input("Enter your choice: "))
        except ValueError:
            print("Enter valid choice!")
            continue
        if choice == 1:
            sql = "SELECT * FROM products ORDER BY  product_name ASC"
            cursor.execute(sql)
        elif choice== 2:
            sql = "SELECT * FROM products ORDER BY  price ASC"
            cursor.execute(sql)
        elif choice== 3:
            sql = "SELECT * FROM products ORDER BY  price DESC"
            cursor.execute(sql)
        else:
            print("Invalid choice!")
            return
        record = cursor.fetchall()
        if record:
            for row in record:
                print(row)
        else:
            print("No products found!")
            break

def inventory_reports():
    ql = "SELECT COUNT(*) FROM products "
    cursor.execute(ql)
    result = cursor.fetchone()
    print("Total products:",result[0])
    q2 = "SELECT SUM(quantity) FROM products"
    cursor.execute(q2)
    result = cursor.fetchone()
    if result:
        print("Total stock:",result[0])
    q3 = "SELECT SUM(quantity * price) FROM products"
    cursor.execute(q3)
    result = cursor.fetchone()
    if result:
        print("Total inventory value:",result[0])
    q4 = "SELECT * FROM products ORDER BY price DESC LIMIT 1"
    cursor.execute(q4)
    result = cursor.fetchone()
    if result:
        print("Highest priced product:")
        print("Product name:", result[1])
        print("Price:",result[3])

def record_sale():
    product_id = int(input("Enter product id: "))
    quantity_sold = int(input("Enter quantity to sell: "))
    if product_id<=0 or quantity_sold <= 0:
        print("Enter valid positive values!")
        return
    sql = "SELECT quantity, price FROM products WHERE product_id = %s"
    value = (product_id,)
    cursor.execute(sql,value)
    product = cursor.fetchone()
    if product is None:
        print("Product not found!")
        return
    available_qty, price = product
    if quantity_sold > available_qty:
        print("Insufficient stock!")
        return
    mydb.autocommit = False
    try:
        # insert sale record:
        sql = "INSERT INTO sales (product_id, quantity_sold, sale_date, selling_price)" \
        "VALUES (%s, %s, CURDATE(), %s)" 
        values = (product_id, quantity_sold, price)
        cursor.execute(sql, values)
        # Reduce product quantity:
        sql = "UPDATE products SET quantity = quantity - %s WHERE product_id = %s"
        value = (quantity_sold, product_id)
        cursor.execute(sql, value)
        mydb.commit()
        print("Sales recorded successfully!")
        print("Total amount:", quantity_sold*price)
    except Exception:
        mydb.rollback()
        print("Sales failed! Transaction rolled back.")
    except ValueError:
        print("Enter numbers only!")
    except Exception as e:
        print("Error:",e)

def view_sales():
    sql = "SELECT * FROM sales"
    cursor.execute(sql)
    sales = cursor.fetchall()
    if not sales:
        print("No sales record found!")
        return
    print("\n" + "="*75)
    print("                           SALES HISTORY")
    print("="*75)
    print(f"{'Sale ID':<10}{'Product ID':<15}{'Quantity':<12}{'Sale Date':<18}{'price':<12}")
    for row in sales:
        print(f"{row[0]:<10}{row[1]:<15}{row[2]:<12}{str(row[3]):<18}{float(row[4]):<15.2f}")
        print("="*75)
    
def total_revenue():
    sql = "SELECT SUM(quantity_sold*selling_price) FROM sales"
    cursor.execute(sql)
    result = cursor.fetchone()
    revenue = result[0] or 0
    print("\n Total revenue:",revenue)

def product_sales_report():
    sql = "SELECT product_id, SUM(quantity_sold), SUM(quantity_sold*selling_price)" \
    " FROM sales GROUP BY product_id"
    cursor.execute(sql)
    records = cursor.fetchall()
    print("\n -------PRODUCT-WISE SALES REPORT-------")
    if not records:
        print("No sales record found!")
        return
    print("-"*75)
    print(f"{'Product ID':<25}{'Quantity_sold':<28}{'Revenue':<25}")
    print("-"*75)
    for row in records:
        print(f"{row[0]:<25}{row[1]:<28}{float(row[2]):<25.2f}")

while True:
    print("\n --------INVENTORY MANAGEMENT SYSTEM--------")
    print("1. Add Product")
    print("2. View Product")
    print("3. Search Product")
    print("4. Update Product")
    print("5. Delete Product")
    print("6. Low Stock Alert")
    print("7. Sort Product")
    print("8. Inventory Reports")
    print("9. Record Sale")
    print("10. View Sale")
    print("11. Total Revenue")
    print("12. Product Sales Report")
    print("13. Exit")
    
    try:
        choice = int(input("Enter your choice: "))
    except ValueError:
        print("Enter a valid choice!")
        continue
    if choice == 1:
        add_product()
    elif choice==2:
        display_products()
    elif choice==3:
        search_product()
    elif choice==4:
        update_product()
    elif choice==5:
        delete_product()
    elif choice==6:
        low_stock_alert()
    elif choice==7:
        sort_products()
    elif choice==8:
        inventory_reports()
    elif choice==9:
        record_sale()
    elif choice==10:
        view_sales()
    elif choice==11:
        total_revenue()
    elif choice==12:
        product_sales_report()
    elif choice==13:
        print("ThankYou!")
        break
    else:
        print("Invalid choice!")       




    
    

        
    

