def create_spend_chart(categories):
    # Calculate withdrawals (spending) per category
    spendings = []
    for category in categories:
        spend = sum(-item["amount"] for item in category.ledger if item["amount"] < 0)
        spendings.append(spend)
        
    total_spent = sum(spendings)
    
    # Calculate percentages rounded down to the nearest 10
    percentages = []
    for spend in spendings:
        if total_spent > 0:
            # Round down to the nearest 10 (e.g., 66.6% -> 60)
            percentage = int((spend / total_spent) * 100 // 10) * 10
        else:
            percentage = 0
        percentages.append(percentage)

    # Build the chart string header
    chart = "Percentage spent by category\n"
    
    # Y-axis from 100 down to 0
    for i in range(100, -1, -10):
        chart += f"{i:>3}| "
        for pct in percentages:
            if pct >= i:
                chart += "o  "
            else:
                chart += "   "
        chart += "\n"
        
    # Horizontal line below the bars
    # Using 3 dashes per category plus 1 extra dash at the end
    chart += "    " + "-" * (len(categories) * 3 + 1) + "\n"
    
    # Find the longest category name to pad vertical alignment
    max_len = max(len(category.name) for category in categories)
    
    # Write names vertically
    for i in range(max_len):
        chart += "     "
        for category in categories:
            if i < len(category.name):
                chart += f"{category.name[i]}  "
            else:
                chart += "   "
        # Only add a newline if it's NOT the last line of names
        if i < max_len - 1:
            chart += "\n"
            
    return chart
