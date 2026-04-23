def human_review(response):
    print("\n--- HUMAN REVIEW REQUIRED ---")
    print(response)
    
    decision = input("Approve response? (yes/edit): ")

    if decision.lower() == "yes":
        return response
    else:
        edited = input("Enter corrected response: ")
        return edited