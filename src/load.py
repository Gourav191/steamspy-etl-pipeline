from psycopg import sql
from psycopg.errors import UniqueViolation


def get_or_create(cursor,table_name,id_column,name_column,value):
    query=sql.SQL("""
        SELECT {id}
        FROM {table}
        WHERE {name} = %s
        """).format(
            id=sql.Identifier(id_column),
            table=sql.Identifier(table_name),
            name=sql.Identifier(name_column)
            )
    cursor.execute(query,(value,))
    result=cursor.fetchone()
    if result is not None:
        return result[0]
    query=sql.SQL("""
        INSERT INTO {table}({field})
        VALUES(%s)
        RETURNING {id}
        """).format(
            table=sql.Identifier(table_name),
            field=sql.Identifier(name_column),
            id=sql.Identifier(id_column)
        )
    cursor.execute(query,(value,))
    return cursor.fetchone()[0]


def insert_junction(cursor,table_name,app_id,second_id):
    query=sql.SQL(""" 
    INSERT INTO {table}
    VALUES (%s,%s)
    ON CONFLICT DO NOTHING
    """).format(
        table=sql.Identifier(table_name)
    )
    cursor.execute(query,(app_id,second_id))


def insert_game_tag(cursor,app_id,tag_id,tag_score):
    query=""" 
    INSERT INTO game_tags
    VALUES (%s,%s,%s)
    ON CONFLICT DO NOTHING
    """
    cursor.execute(query,(app_id,tag_id,tag_score))


def insert_game(cursor,game_data):
    query="""
    INSERT INTO games
    VALUES(%s,%s)
    """
    cursor.execute(query,(game_data["app_id"],game_data["game_name"]))


def insert_snapshot(cursor,snapshot_data):
    query="""
    INSERT INTO game_snapshots(
        app_id,
        price,
        initial_price,
        is_free,
        positive_reviews,
        negative_reviews,
        owners_min,
        owners_max,discount_percent)
    VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s)
    """
    cursor.execute(query,(
        snapshot_data["app_id"],
        snapshot_data["price"],
        snapshot_data["initialprice"],
        snapshot_data["is_free"],
        snapshot_data["positive_reviews"],
        snapshot_data["negative_reviews"],
        snapshot_data["owners_min"],
        snapshot_data["owners_max"],
        snapshot_data["discount_percent"],
    ))


def load_game(logger,conn,transformed):
    cursor=conn.cursor()
    
    app_id=transformed.game_data["app_id"]
    
    try:
        
        insert_game(cursor,transformed.game_data)
        insert_snapshot(cursor,transformed.snapshot_data)
        
        for genre in transformed.genres:
            genre_id=get_or_create(cursor,"genres","genre_id","genre_name",genre)
            insert_junction(cursor,"game_genres",app_id,genre_id)
            
        for developer in transformed.developers:
            developer_id=get_or_create(cursor,"developers","developer_id","developer_name",developer)
            insert_junction(cursor,"game_developers",app_id,developer_id)
            
        for publisher in transformed.publishers:
            publisher_id=get_or_create(cursor,"publishers","publisher_id","publisher_name",publisher)
            insert_junction(cursor,"game_publishers",app_id,publisher_id)
            
        for language in transformed.languages:
            lang_id=get_or_create(cursor,"languages","lang_id","lang_name",language)
            insert_junction(cursor,"game_languages",app_id,lang_id)
            
        for tag in transformed.tags:
            tag_id=get_or_create(cursor,"tags","tag_id","tag_name",tag["name"])
            insert_game_tag(cursor,app_id,tag_id,tag["score"])
            
        conn.commit()
        # logger.info(f"Game with id {app_id} inserted successfully")
    except UniqueViolation:
        logger.exception(f"Game already exists in the database with id {app_id}")
        conn.rollback()
    except Exception:
        logger.exception(f"Failed to insert game with id: {app_id}")
        conn.rollback()
    finally:
        cursor.close()