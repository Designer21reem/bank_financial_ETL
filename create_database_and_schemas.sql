--create database Bank
--go
--use Bank

-- create bronze schema put first check if not exist

if not exists (select * from sys.schemas where [name] ='bronze')
begin
    exec('create schema bronze')
end;

---
go
---
-- create silver schema put first check if not exist  

if not exists (select * from sys.schemas where [name]='silver')
begin
   exec('create schema silver')
end;

---
go
---
-- create gold schema put first check if not exist  

if not exists (select * from sys.schemas where [name]='gold')
begin
    exec('create schema gold')
end ;

---
go
---