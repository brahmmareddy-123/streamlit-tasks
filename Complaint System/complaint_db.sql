create database complaint_db;
use complaint_db;
create table complaints(id int auto_increment primary key, name varchar(100), email varchar(100), catogory varchar(50), description TEXT, status varchar(30) Default 'Open', created_at timestamp default current_timestamp);
describe complaints;