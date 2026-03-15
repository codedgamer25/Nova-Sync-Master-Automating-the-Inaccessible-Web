import pandas as pd
import os

def create_mock_excel():
    data = {
        "RequestID": ["REQ-5001", "REQ-5002", "", "REQ-5003", "REQ-5004", "REQ-5005"],
        "EmployeeName": ["J. Smith", "M. Scott", "---", "P. Gibbons", "B. Lumbergh", "D. Schrute"],
        "Origin": ["San Francisco AGI Lab", "Boston AGI Lab", "Unknown", "San Francisco AGI Lab", "Boston AGI Lab", "San Francisco AGI Lab"],
        "Destination": ["Proxima Centauri b", "Ross 128 b", "Missing", "Teegarden's Star b", "TRAPPIST-1e", "Wolf 1061c"],
        "Passengers": [2, 1, 0, 4, 1, 2],
        "FlightClass": ["Economy", "Business", "N/A", "Economy", "First Class", "Economy"],
        "Status": ["Pending", "Pending", "Ignored - Missing Info", "Pending", "Completed", "Rejected"],
        "Manager_Approval": ["Yes", "Yes", "N/A", "Yes", "No", "No"],
        "Notes": ["Client meeting in Vegas", "Quarterly review", "Needs destination", "Team offsite", "Conference", "Duplicate request"],
        "Cost_Center_Code": ["CC-842", "CC-842", "CC-101", "CC-900", "CC-202", "CC-842"]
    }
    df = pd.DataFrame(data)
    
    os.makedirs('data', exist_ok=True)
    file_path = os.path.join('data', 'pending_orders.xlsx')
    df.to_excel(file_path, index=False)
    print(f"Mock Excel file created at {file_path}")

if __name__ == "__main__":
    create_mock_excel()
