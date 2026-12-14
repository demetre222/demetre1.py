def commission_fee(func):
    def wrapper(balance, amount, *args, **kwargs):
        fee = 1
        total_required = amount + fee

        if balance < total_required:
            return (
                f"შეცდომა: ანგარიშზე არ არის საკმარისი თანხა "
                f"(საჭიროა {total_required} ლარი საკომისიოს ჩათვლით, ბალანსია {balance} ლარი)."
            )

        new_balance_after_fee = balance - fee
        return func(new_balance_after_fee, amount, *args, **kwargs)

    return wrapper


@commission_fee
def make_transaction(balance, amount):
    remaining_balance = balance - amount
    return f"ტრანზაქცია წარმატებით შესრულდა! გადახდილია {amount} ლარი, დარჩენილი ბალანსია: {remaining_balance} ლარი."


# ტესტირება
print(make_transaction(100, 30))  # 100 - 1 (საკომისიო) - 30 = 69 ლარი
print(make_transaction(30, 30))   # საჭიროა 31 ლარი -> შეცდომის ტექსტი