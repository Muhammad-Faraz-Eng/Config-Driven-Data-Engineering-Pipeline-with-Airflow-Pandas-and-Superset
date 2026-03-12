-- postgres_dwh
CREATE SCHEMA raw;
CREATE SCHEMA staging;
CREATE SCHEMA marts;
CREATE SCHEMA metadata;


CREATE TABLE metadata.pipeline_state (
    pipeline_name TEXT PRIMARY KEY,
    last_success_at TIMESTAMP
);

CREATE TABLE raw.orders (
    order_id TEXT PRIMARY KEY,
    customer_id TEXT,
    order_status TEXT,
    order_purchase_timestamp TIMESTAMP,
    order_approved_at TIMESTAMP,
    order_delivered_carrier_date TIMESTAMP,
    order_delivered_customer_date TIMESTAMP,
    order_estimated_delivery_date TIMESTAMP
);


CREATE TABLE raw.order_items (
    order_id TEXT,
    order_item_id INT,
    product_id TEXT,
    seller_id TEXT,
    shipping_limit_date TIMESTAMP,
    price NUMERIC,
    freight_value NUMERIC
);

CREATE TABLE raw.customers (
    customer_id TEXT PRIMARY KEY,
    customer_unique_id TEXT,
    customer_zip_code_prefix INT,
    customer_city TEXT,
    customer_state TEXT
);

CREATE TABLE raw.products (
    product_id TEXT PRIMARY KEY,
    product_category_name TEXT,
    product_name_length INT,
    product_description_length INT,
    product_photos_qty INT,
    product_weight_g INT,
    product_length_cm INT,
    product_height_cm INT,
    product_width_cm INT
);

CREATE TABLE raw.sellers (
    seller_id TEXT PRIMARY KEY,
    seller_zip_code_prefix INT,
    seller_city TEXT,
    seller_state TEXT
);

CREATE TABLE raw.order_payments (
    order_id TEXT,
    payment_sequential INT,
    payment_type TEXT,
    payment_installments INT,
    payment_value NUMERIC
);

CREATE TABLE raw.order_reviews (
    review_id TEXT,
    order_id TEXT,
    review_score INT,
    review_comment_title TEXT,
    review_comment_message TEXT,
    review_creation_date TIMESTAMP,
    review_answer_timestamp TIMESTAMP
);

CREATE TABLE raw.geolocation (
    geolocation_zip_code_prefix INT,
    geolocation_lat FLOAT,
    geolocation_lng FLOAT,
    geolocation_city TEXT,
    geolocation_state TEXT
);


-- To copy batch files to raw tables 
\copy raw.orders
FROM 'datasets/olist_orders_dataset.csv'
DELIMITER ','
CSV HEADER;

\copy raw.order_items
FROM 'datasets/olist_order_items_dataset.csv'
DELIMITER ','
CSV HEADER;

\copy raw.customers
FROM 'datasets/olist_customers_dataset.csv'
DELIMITER ','
CSV HEADER;

\copy raw.products
FROM 'datasets/olist_products_dataset.csv'
DELIMITER ','
CSV HEADER;

\copy raw.sellers
FROM 'datasets/olist_sellers_dataset.csv'
DELIMITER ','
CSV HEADER;

\copy raw.order_payments
FROM 'datasets/olist_order_payments_dataset.csv'
DELIMITER ','
CSV HEADER;

\copy raw.order_reviews
FROM 'datasets/olist_order_reviews_dataset.csv'
DELIMITER ','
CSV HEADER;

\copy raw.geolocation
FROM 'datasets/olist_geolocation_dataset.csv'
DELIMITER ','
CSV HEADER;