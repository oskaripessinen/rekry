from app.scrapers.te_palvelut import scrape_te_palvelut
from app.scrapers.duunitori import scrape_duunitori
from app.database import SessionLocal

def run_all_scrapers():
    db = SessionLocal()
    try:
        scrape_te_palvelut(db)
        scrape_duunitori(db)
    except Exception as e:
        print(f"Virhe: {e}")
        db.rollback()
    finally:
        db.close()