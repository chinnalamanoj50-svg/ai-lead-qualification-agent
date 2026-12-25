def qualify_lead(customer_message):

    print("AI LEAD QUALIFICATION AGENT")
    print("---------------------------")

    print("\nCustomer enquiry:")
    print(customer_message)

    # Basic keyword-based qualification
    message = customer_message.lower()

    if "budget" in message and "next week" in message:
        lead_status = "Hot"
    elif "budget" in message or "interested" in message:
        lead_status = "Warm"
    else:
        lead_status = "Cold"

    print("\nLead Status:", lead_status)

    return lead_status


if __name__ == "__main__":

    enquiry = input("Enter customer enquiry: ")

    result = qualify_lead(enquiry)

    print("\nFinal Result:", result)
