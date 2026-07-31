from models.transformed_game import TransformedGame

def transform_data(data):
    transformed=TransformedGame()
# GAME DATA
    transformed.game_data["app_id"]=data["appid"]
    transformed.game_data["game_name"]=data["name"]
# SNAPSHOT
    transformed.snapshot_data["app_id"]=data["appid"]
    price=int(data["price"])
    transformed.snapshot_data["price"]=price
    transformed.snapshot_data["initialprice"]=int(data["initialprice"])
    if price==0:
        transformed.snapshot_data["is_free"]=True
    else:
        transformed.snapshot_data["is_free"]=False
    transformed.snapshot_data["positive_reviews"]=data["positive"]
    transformed.snapshot_data["negative_reviews"]=data["negative"]
    owners=data["owners"].split("..")
    transformed.snapshot_data["owners_min"]=int(owners[0].strip().replace(",",""))
    transformed.snapshot_data["owners_max"]=int(owners[1].strip().replace(",",""))
    transformed.snapshot_data["discount_percent"]=int(data["discount"])
# GENRE
    genres=data["genre"].split(",")
    for genre in genres:
        transformed.genres.append(genre.strip())
# DEVELOPERS
    developers=data["developer"].split(",")
    for developer in developers:
        transformed.developers.append(developer.strip())
# PUBLISHERS
    publishers=data["publisher"].split(",")
    for publisher in publishers:
        transformed.publishers.append(publisher.strip())
# LANGUAGES
    languages=data["languages"].split(",")
    for language in languages:
        transformed.languages.append(language.strip())
# TAGS
    for name,score in data["tags"].items():
        transformed.tags.append({"name":name,"score":score})

    return transformed