CREATE DATABASE attendance_db;
USE attendance_db;
CREATE TABLE attendance( id INT auto_increment primary key, roll_no varchar(20), name varchar(100), class varchar(50));
drop table attendance;


CREATE TABLE student( id INT auto_increment primary key, roll_no varchar(20), name varchar(100), class varchar(50));
create table attendance(id INT auto_increment primary key, student_id int, date date, status varchar(10), foreign key(student_id) references student(id));
create table marks(id int auto_increment primary key, student_id int, subject varchar(50), marks int, foreign key(student_id) references student(id));
use attendance_db;
show tables;