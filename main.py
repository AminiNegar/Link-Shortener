from fastapi import FastAPI, HTTPException, Depends
from sqlalchemy.orm import Session
from Schema import Base, URL, Click 
from database import engine, SessionLocal
from fastapi import Request
from fastapi.responses import RedirectResponse
import requests
from fastapi.responses import HTMLResponse
import re



app = FastAPI()
Base.metadata.create_all(bind=engine)
def get_db() :
    db = SessionLocal()
    try :
        yield db
    finally :
        db.close()

def encode_id(id_num: int) -> str:
    chars = "0123456789abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
    if id_num == 0: return chars[0]
    ret = ""
    while id_num > 0:
        ret = chars[id_num % 62] + ret
        id_num //= 62
    return ret

def get_country_from_ip(ip_address: str):
    try:
        if ip_address == "127.0.0.1":
            return "Localhost"
            
        response = requests.get(f"http://ip-api.com/json/{ip_address}")
        data = response.json()
        return data.get("country", "Unknown")
    except:
        return "Unknown"


@app.get("/all-links")
def get_all(db: Session = Depends(get_db)):
    all_links = db.query(URL).all()
    
    unique_links = {}
    for link in all_links:
        clean_url = link.original_url.strip().rstrip('/')
        
        unique_links[clean_url] = {
            "short_code": link.short_code,
            "original_url": clean_url
        }
    
    return list(unique_links.values())


@app.post("/shorten")
def shorten_url(original_url: str, db: Session = Depends(get_db)):
    url = original_url.strip().rstrip('/').lower()
    
    url = re.sub(r'^https?://(www\.)?', 'https://', url)
    if not url.startswith('http'):
        url = 'https://' + url

    existing = db.query(URL).filter(URL.original_url == url).first()
    if existing:
        return {"short_url": f"http://localhost:8000/{existing.short_code}"}

    new_url = URL(original_url=url)
    db.add(new_url)
    db.commit()
    db.refresh(new_url)
    short_code = encode_id(new_url.id)
    new_url.short_code = short_code
    db.commit()
    
    return {"short_url": f"http://localhost:8000/{short_code}"}



@app.get("/{short_code}")
def redirect_to_url(short_code: str, request: Request, db: Session = Depends(get_db)):
    link_record = db.query(URL).filter(URL.short_code == short_code).first()
    
    if link_record:
        new_click = Click(
            link_id=link_record.id,
            ip_address=request.client.host,
            country=get_country_from_ip(request.client.host)
        )
        db.add(new_click)
        db.commit() 
        
        return RedirectResponse(url=link_record.original_url)
    
    raise HTTPException(status_code=404, detail="Link not found")



@app.get("/stats/{short_code}")
def get_link_stats(short_code: str, db: Session = Depends(get_db)):
    link = db.query(URL).filter(URL.short_code == short_code).first()
    if not link:
        raise HTTPException(status_code=404, detail="Link not found")
    
    clicks = db.query(Click).filter(Click.link_id == link.id).all()
    
    countries = {}
    browsers = {}
    
    for click in clicks:
        c_name = getattr(click, 'country', 'Unknown') or 'Unknown'
        countries[c_name] = countries.get(c_name, 0) + 1
        
        ua_string = click.user_agent.lower()
        if 'chrome' in ua_string and 'edg' not in ua_string: browser = 'Chrome'
        elif 'firefox' in ua_string: browser = 'Firefox'
        elif 'safari' in ua_string and 'chrome' not in ua_string: browser = 'Safari'
        elif 'edg' in ua_string: browser = 'Edge'
        else: browser = 'Other'
        
        browsers[browser] = browsers.get(browser, 0) + 1
    
    return {
        "country_stats": countries,
        "browser_stats": browsers,
        "total_clicks": len(clicks)
    }
@app.get("/", response_class=HTMLResponse)
def read_root():
    with open("index.html", "r", encoding="utf-8") as f:
        return f.read()