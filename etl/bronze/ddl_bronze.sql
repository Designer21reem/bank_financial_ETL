--------------------------------------------
-- create client table
--------------------------------------------
if OBJECT_ID('bronze.client') is not null
    drop table bronze.client;
go

create table bronze.client(
  client_id int ,
  birth_number int,
  district_id int
);
--------------------------------------------

--------------------------------------------
-- create client table
--------------------------------------------
if OBJECT_ID('bronze.account') is not null
   drop table bronze.account;
go 

create table bronze.account(
  account_id int,
  district_id int,
  frequency nvarchar(50),
  account_date int
);
--------------------------------------------

--------------------------------------------
-- create card table
--------------------------------------------
if OBJECT_ID('bronze.card') is not null
   drop table bronze.card;
go 

create table bronze.card(
   card_id int,
   disp_id int,
   type_card nvarchar(50),
   issued nvarchar(50)
);
--------------------------------------------

--------------------------------------------
-- create disp table
--------------------------------------------
if OBJECT_ID('bronze.disp') is not null
   drop table bronze.disp;
go
create table bronze.disp(
  disp_id int,
  client_id int,
  account_id int,
  type_disp nvarchar(50)
);
--------------------------------------------

--------------------------------------------
-- create district table
--------------------------------------------
if OBJECT_ID('bronze.district') is not null
   drop table bronze.district;
go

create table bronze.district(
 a1 int,
 a2 nvarchar(50),
 a3 nvarchar(50),
 a4 int,
 a5 int,
 a6 int,
 a7 int,
 a8 int,
 a9 int,
 a10 nvarchar(50),
 a11 int,
 a12 nvarchar(50),
 a13 nvarchar(50),
 a14 int,
 a15 nvarchar(50),
 a16 int
);
--------------------------------------------

--------------------------------------------
-- create loan table
--------------------------------------------
if OBJECT_ID('bronze.loan') is not null
  drop table bronze.loan;
go 

create table bronze.loan(
  loan_id int,
  account_id int,
  date_loan int, 
  amount int,
  duration int,
  payments decimal(10,2),
  status nvarchar(50)
);
--------------------------------------------

--------------------------------------------
-- create order table
--------------------------------------------
if OBJECT_ID('bronze.orders') is not null
   drop table bronze.orders;
go

create table bronze.orders(
  order_id int,
  account_id int,
  bank_to nvarchar(50),
  account_to int,
  amount decimal(10,2),
  k_symbol nvarchar(50)
);
--------------------------------------------

--------------------------------------------
-- create trans table
--------------------------------------------
if OBJECT_ID('bronze.trans') is not null
   drop table bronze.trans ;
go 

create table bronze.trans(
   trans_id int,
   account_id int,
   date_trans int,
   type_trans nvarchar(50),
   operation nvarchar(50),
   amount decimal(10,2),
   balance decimal(10,2),
   k_symbol nvarchar(50),
   bank nvarchar(50),
   account int
);