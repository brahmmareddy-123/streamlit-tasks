create database billing_db;
use billing_db;

create table products(id int auto_increment primary key, name varchar(100), price decimal(10,2), stock int);
CREATE TABLE bills (id INT AUTO_INCREMENT PRIMARY KEY,bill_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,total_amount DECIMAL(10,2));
create table bill_items(id int auto_increment primary key, bill_id int,product_id int, quantity int, foreign key(bill_id) references bills(id), foreign key(product_id) references products(id));
show tables;