from database import get_db

def checkout_logic():
    db = get_db()
    
    # Use SQL SUM aggregation for efficient calculation
    result = db.execute("SELECT SUM(fee) FROM events").fetchone()
    
    # Uncomment this line initially for the crash screenshot task
    # 1 / 0 
    
    # Handle case where no events exist (SUM returns None)
    total = result[0] if result[0] is not None else 0
    
    return total