import joblib
import pandas as pd

def get_valid_input(prompt, is_float=False):
    """Helper function to handle empty or invalid inputs."""
    while True:
        user_input = input(prompt).strip()
        if not user_input:
            print("❌ Input cannot be empty. Please enter a number.")
            continue
        try:
            return float(user_input) if is_float else int(user_input)
        except ValueError:
            print("❌ Invalid input. Please enter a numeric value.")

def predict_lead():
    # Load the trained model
    try:
        model = joblib.load('lead_model.pkl')
    except:
        print("❌ Error: lead_model.pkl not found. Run model_train.py first!")
        return

    print("\n--- 🚀 AI Lead Scoring System ---")
    
    # Using our helper function to prevent crashes
    pv = get_valid_input("Enter Page Views: ")
    tos = get_valid_input("Enter Time on Site (mins): ", is_float=True)
    ec = get_valid_input("Enter Email Clicks: ")
    dw = get_valid_input("Downloaded Whitepaper? (1 for Yes, 0 for No): ")

    # Create a dataframe for the input
    new_lead = pd.DataFrame([[pv, tos, ec, dw]], 
                            columns=['page_views', 'time_on_site', 'email_clicks', 'downloaded_whitepaper'])

    prediction = model.predict(new_lead)[0]
    probability = model.predict_proba(new_lead)[0][1]

    print("-" * 30)
    print(f"RESULT: {'🔥 HIGH PRIORITY' if prediction == 1 else '❄️ LOW PRIORITY'}")
    print(f"CONVERSION PROBABILITY: {probability:.2%}")
    print("-" * 30)

if __name__ == "__main__":
    predict_lead()