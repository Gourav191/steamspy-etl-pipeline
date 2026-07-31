import requests
from config import STEAM_SPY_API_URL

def get_page(logger,page):
    page_params={
        "request":"all",
        "page":page,
        }
    try:
        page=requests.get(STEAM_SPY_API_URL,params=page_params,timeout=15)
        page.raise_for_status()
        return page.json()
    except requests.RequestException:
        logger.exception("Failed to get page")
        return None

def get_steam_data(logger,game_app_id):
    app_params={
        "request":"appdetails",
        "appid":game_app_id,
    }
    try:
        response=requests.get(STEAM_SPY_API_URL,params=app_params,timeout=15)
        response.raise_for_status()
        return response.json()
    except requests.RequestException:
        logger.exception(f"Failed to get Steamspy data")
        return None
    
def extract(logger):
    current_page=0
    while(True):
        logger.info(f"Processing page {current_page}")
        page=get_page(logger,current_page)
        if not page :
            break
        for game in page.values():
            full_details=get_steam_data(logger,game["appid"])
            
            if full_details is not None:
                yield full_details
        current_page+=1