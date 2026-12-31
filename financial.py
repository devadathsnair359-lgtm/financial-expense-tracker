import datetime
import json
print("FINANCE EXPENSE TRACKER")
def balance():
	current=25000
	for t in transaction:
		if "transaction id" in t:
			current+=t["amount"]
		if "expense id" in t:
			current-=t["amount"]
	return current
try:
	with open("transaction.json","r") as f:
		transaction=json.load(f)
except FileNotFoundError:
	transaction=[]

inc_id=100
exp_id=100
for t in transaction:
	if "transaction id" in t:
		if t["transaction id"]>=inc_id:
			inc_id=t["transaction id"]+1
	if "expense id" in t:
		if t["expense id"]>=exp_id:
			exp_id=t["expense id"]+1


def add():
	global inc_id,exp_id
	print("1.Income")
	print("2.Expense")
	while True:
		try:
			choice2=int(input("enter your choice "))
			if choice2==1:
				print("Income selected")
				source=input("Enter how did you get income").strip()
				while not source or not any(char.isalpha() for char in source):
					print("invalid source")
					source=input("Enter how did you get income").strip()
				while True:
					try:
						amount=int(input("enter the amount"))
						if amount<=0:
							print("enter the valid amount")
							continue
						break

					except ValueError:
						print("enter the valid amount")
				today=datetime.datetime.now()
				date=today.strftime("%d-%m-%y")
				print("income id:",inc_id)
				print("Amount credited from:",source)
				print("Amount",amount)
				print("Date:",date)

				record1={"mode":"income",
				"transaction id":inc_id,"source":source,"amount":amount,"date":date}
				transaction.append(record1)
				inc_id+=1
				break
			elif choice2==2:
				print("Expense selected")
				print("1. Food")
				print("2. Transportation")
				print("3. Shopping")
				while True:
					try:
						category = int(input("Choose expense category: "))
						if category not in [1,2,3]:
							print("pls enter 1,2,3")
							continue
					except ValueError:
						print("enter valid category")
						continue

					break
				if category == 1:
						print("Category:Food")
						food=input("enter the food item")
						while not food or not any(char.isalpha() for char in food):
								print("invalid specification")
								food=input("enter the food item")
						while True:
							try:
								price=int(input("enter the amount spent"))
								if price<=0:
									print(" enter valid price")
									continue
								if price>balance():
									print("insufficient balance")
									continue
								break
							except ValueError:
								print("invalid specification")
						category_name="food"
						description=food
						expense_amount=price

				elif category==2:
					print("Category:Transportation")
					type=input("Enter the type of Transformation")
					while not type or not any(char.isalpha() for char in type):
						print("enter a valid Transportation type")
						type=input("Enter the type of Transformation")
					while True:
						try:
							spend=int(input("Enter the amount spent"))
							if spend<=0:
								print("enter valid amount ")
								continue
							if spend > balance():
								print("insufficient balance")
								continue
							break
						except ValueError:
							print("enter valid amount")
					category_name="transportation"
					description=type
					expense_amount=spend
				elif category==3:
					print("Category:Shopping")
					item=input("Enter the type of Shopping")
					while not item or not any(char.isalpha() for char in item):
						print("enter a valid item")
						item=input("Enter the type of Shopping")
					while True:
						try:
							exps=int(input("Enter the amount spend"))

							if exps<=0:
								print("enter valid amount ")
								continue
							if exps > balance():
								print("insufficient balance")
								continue
							break

						except ValueError:
							print("enter valid amount")

					category_name="shopping"
					description=item
					expense_amount=exps

				date=datetime.datetime.now().strftime("%d-%m-%y")

				record2={"mode":"expense",
					"category":category_name,
					"description":description,
					"amount":expense_amount,"date":date,"expense id":exp_id}

				transaction.append(record2)


				print("Expense updated")
				print("Expense category:", category_name)
				print("Description:", description)
				print("Amount spent:", expense_amount)
				print("Expense ID:", exp_id)
				print("Date:", date)


				exp_id+=1
				break




			else:

				print("pls enter 1 or 2")
				continue
		except ValueError:
			print("enter a valid choice")
			continue

	backup()
def edit():
	while True:
		try:
			mode=input("enter the type of transaction").lower()
			while mode not in ("income","expense"):
				print("enter a valid transaction type")
				mode=input("enter the type of transaction").lower()
			while True:
				try:
					eid = int(input("enter the id of the transaction"))
					break
				except ValueError:
					print("enter valid id")




			if mode=="income":
				key= "transaction id"
			elif mode=="expense":
				key= "expense id"

			rec=None
			for t in transaction:
				if key in t and t[key]==eid:
					rec=t
					break
			if rec==None:
				print("transaction id not found")
				continue
			else:
				if mode == "income":
					rewrite=input("enter the data to rewrite").lower()
					while rewrite not in ("source","amount"):
						print("you cant edit that sorry")
						rewrite=input("enter the data to rewrite").lower()
					if rewrite=="source":
						new_s=input("enter the new transaction source").strip()
						while not new_s or not all(c.isalpha() or c.isspace() for c in new_s):
							print("enter a valid transaction source")
							new_s=input("enter the new transaction source").strip()
						rec["source"]=new_s
						print("data updated successfully")

					elif rewrite =="amount":

						while True:
							try:
								new_amount=int(input("enter the new amount "))
								if new_amount<=0:
									print("enter valid amount ")
									continue
								break
							except ValueError:
								print("enter valid amount")

						rec["amount"]=new_amount
						print("data update successfully")

				elif mode=="expense":
					re_exp=input("enter the data to rewrite").lower()
					while re_exp not in ("description","amount"):
						print("you cant edit that sorry")
						re_exp=input("enter the data to rewrite").lower()
					if re_exp=="description":
						desc=input("enter the new description").strip()
						while not desc or not all(c.isalpha() or c.isspace() for c in desc):
							print("enter a valid description")
							desc=input("enter the new description").strip()
						rec["description"]=desc
						print("data updated successfully")

					if re_exp=="amount":
						while True:
							try:
								new_amount=int(input("enter the new amount "))
								if new_amount<=0:
									print("enter valid amount ")
									continue
								if new_amount-rec["amount"]>balance():
									print("insufficient balance")
									continue
								break
							except ValueError:
								print("enter valid amount")

						rec["amount"]=new_amount
						print("data updated successfully")
			backup()

		except ValueError:
			print("enter a valid statement")
		break
def delete():
	while True:
		try:
			dele=input("enter the transaction type yu want to delete").lower()
			if dele not in ("income","expense"):
				print("enter a valid transaction type")
				continue
			while True:
				try:
					eid = int(input("enter the id of the transaction to delete"))
					break
				except ValueError:
					print("enter valid id")

			if dele=="income":
				key= "transaction id"
			elif dele=="expense":
				key= "expense id"


			rec=None
			for t in transaction:
				if key in t and t[key]==eid:
					rec=t
					break

			if rec==None:
				print("transaction id not found")
				continue

			confirm=input("are yu sure yu want to delete?(yes/no)").strip().lower()
			if confirm=="yes":
				transaction.remove(rec)
				backup()
				print("data deleted successfully")
			else:
				print("cancelled")

		except ValueError:
			print("enter a valid statement")
		break
def view():
	if not transaction:
		print("transaction not found")
	else:
		type=input("enter the transaction type yu want to view").lower()
		while type not in ("income","expense","all"):
			print("enter a valid transaction type")
			type=input("enter the transaction type yu want to view").lower()

		if type=="all":
			for t in transaction:
				print(t)
		else:
			if type=="income":
				key="transaction id"
			elif type=="expense":
				key="expense id"
			found=False
			for t in transaction:
				if key in t:
					found=True
					print(t)
			if not found:
				print("transaction type not found")

def summary():
	total_inc=0
	total_exp=0
	for t in transaction:
		if "transaction id" in t:
			total_inc+=t["amount"]
		if "expense id" in t:
			total_exp+=t["amount"]
	remain=balance()
	print("total income",total_inc)
	print("total expense",total_exp)
	print("balance",remain)
def backup():
	with open("transaction.json","w") as file:
		json.dump(transaction,file, indent=4)

	print("transaction stored successfully")


while True:
	print("your current balance",balance())


	print("1. Add Transaction")
	print("2. Edit Transaction")
	print("3. Delete Transaction")
	print("4. View Transaction History")
	print("5. View Financial Summary")
	print("0. Exit")



	try:
		choice=int(input("enter your choice"))

		if choice==1:
			add()
		elif choice==2:
			edit()
		elif choice==3:
			delete()
		elif choice==4:
			view()
		elif choice==5:
			summary()
		elif choice==0:
			print("thank you")
			break
	except ValueError:
		print("Enter a valid choice")
	
