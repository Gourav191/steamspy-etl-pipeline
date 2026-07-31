CREATE TABLE Games(
    app_id INT PRIMARY KEY,
    game_name VARCHAR(255) NOT NULL
);

CREATE TABLE Game_Snapshots(
    app_id INT,
    snapshot_date DATE,
    price DECIMAL(10,2),
    initial_price DECIMAL(10,2),
    is_free BOOLEAN,
    positive_reviews INT,
    negative_reviews INT,
    owners_min BIGINT,
    owners_max BIGINT,
    discount_percent SMALLINT,
    PRIMARY KEY (app_id, snapshot_date),
    FOREIGN KEY (app_id)
        REFERENCES Games(app_id)
        ON DELETE CASCADE
);

CREATE TABLE Genres(
    genre_id SERIAL PRIMARY KEY,
    genre_name VARCHAR(50) NOT NULL UNIQUE
);

CREATE TABLE Game_Genres(
    app_id INT,
    genre_id INT,
    PRIMARY KEY(app_id, genre_id),
    FOREIGN KEY(app_id)
        REFERENCES Games(app_id)
        ON DELETE CASCADE,
    FOREIGN KEY(genre_id)
        REFERENCES Genres(genre_id)
        ON DELETE CASCADE
);

CREATE TABLE Developers(
    developer_id SERIAL PRIMARY KEY,
    developer_name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE Game_Developers(
    app_id INT,
    developer_id INT,
    PRIMARY KEY(app_id, developer_id),
    FOREIGN KEY(app_id)
        REFERENCES Games(app_id)
        ON DELETE CASCADE,
    FOREIGN KEY(developer_id)
        REFERENCES Developers(developer_id)
        ON DELETE CASCADE
);

CREATE TABLE Publishers(
    publisher_id SERIAL PRIMARY KEY,
    publisher_name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE Game_Publishers(
    app_id INT,
    publisher_id INT,
    PRIMARY KEY(app_id, publisher_id),
    FOREIGN KEY(app_id)
        REFERENCES Games(app_id)
        ON DELETE CASCADE,
    FOREIGN KEY(publisher_id)
        REFERENCES Publishers(publisher_id)
        ON DELETE CASCADE
);

CREATE TABLE Languages(
    lang_id SERIAL PRIMARY KEY,
    lang_name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE Game_Languages(
    app_id INT,
    lang_id INT,
    PRIMARY KEY(app_id, lang_id),
    FOREIGN KEY(app_id)
        REFERENCES Games(app_id)
        ON DELETE CASCADE,
    FOREIGN KEY(lang_id)
        REFERENCES Languages(lang_id)
        ON DELETE CASCADE
);

CREATE TABLE Tags(
    tag_id SERIAL PRIMARY KEY,
    tag_name VARCHAR(100) NOT NULL UNIQUE
);

CREATE TABLE Game_Tags(
    app_id INT,
    tag_id INT,
    tag_score INT,
    PRIMARY KEY(app_id, tag_id),
    FOREIGN KEY(app_id)
        REFERENCES Games(app_id)
        ON DELETE CASCADE,
    FOREIGN KEY(tag_id)
        REFERENCES Tags(tag_id)
        ON DELETE CASCADE
);