import requests
import time 
import csv
from pathlib import Path
import os
from datetime import datetime

class books:
    def search_api(self,name):
        try:
            url=f'https://openlibrary.org/search.json?q={name}'
            params={
                "fields": "key,title,author_name,subject,first_publish_year",
                "limit": 10
            }
            resposnce=requests.get(url,params=params,timeout=10)
            if resposnce.status_code ==200:
                print('data is retrived\n')
            read=resposnce.json()
            keys=False
            count=1
            data=[]
            path=Path('book.csv')
            path.touch(exist_ok=True)
            for i in read['docs']:
                time.sleep(0.5)
                print(count)
                print(f"title         :{i.get('title')}")
                print(f"Author name   :{i.get('author_name')}")
                print(f"PUblish date  :{i.get('first_publish_year')}")
                print(f"Book id       :{i.get('key')}")
                subject=i.get('subject',[])
                category = subject[0] if subject else "Other"
                print(f'Category      :{category}')
                print()
                book={
                    'book id':i.get('key',None),
                    'title':i['title'],
                    'Auther name':i.get('author_name',[]),
                    'category':category,
                    'Publish date':i.get('first_publish_year',None),
                    'states':'Available'
                }
                count+=1
                keys=True
                data.append(book)
            if keys:
                print('do you want to add \n1.all book \n2.only one book\n3.exist')
                add=int(input('enter your choice:'))

                if add==3:
                    return
                elif add==1:                
                    with open('book.csv',"a+",newline='',encoding='utf-8')as file:
                        write=csv.DictWriter(file,fieldnames=['book id','title','Auther name','category','Publish date','states'])
                        if os.path.getsize('book.csv')==0:
                            write.writeheader()
                            write.writerows(data)
                            print('\n data is added \n')
                        else:
                            write.writerows(data)
                            print('\n data is added \n')
                elif add==2:
                    print('--------------------')
                    for i,j in enumerate(data,start=1):
                        print(f"{i}.{j['title']}")
                    print('--------------------')
                    o=int(input('which book do you waht to add enter the book number to add :'))
                    one_data=[]
                    for i,j in enumerate(data,start=1):
                        if i == o:
                            one_book=j.copy()
                            one_data.append(one_book)
                            found=True
                    if found:
                        with open('book.csv',"a+",newline='',encoding='utf-8')as file:
                            write=csv.DictWriter(file,fieldnames=['book id','title','Auther name','category','Publish date','states'])
                            if os.path.getsize('book.csv')==0:
                                write.writeheader()
                                write.writerows(one_data)
                                print('\n data is added \n')
                            else:
                                write.writerows(one_data)
                                print('\n data is added \n')
                    else:
                        print('wront number enter againg')
                else:
                    print('wrong choice enter again')
            else:
                print('dont found the data enter againg')
        except (requests.RequestException, ValueError, OSError, csv.Error) as e:
            print('Error in search_api:', e) 

    def see(self):
        try:
            found=True
            path=Path('book.csv')
            if not path.exists():
                print('file not found first add data then you can see the data')
                found=False
            if os.path.getsize('book.csv')==0:
                print('file is empty')
                found=False
            if found==True:    
                with open('book.csv','r',newline='',encoding='utf-8')as file:
                    read=csv.DictReader(file)
                    return list(read)
        except (OSError, csv.Error) as e:
            print('Error reading product data:', e)
            return []
        
    def view_books(self):
        try:
            read=self.see()
            count=1
            found=False
            for i in read:
                time.sleep(0.5)
                print(count)
                print(f"title         :{i['title']}")
                print(f"Author name   :{i['Auther name']}")
                print(f"PUblish date  :{i['Publish date']}")
                print(f"category      :{i['category']}")
                print(f"Book id       :{i['book id']}")
                print(f'states        :{i['states']}')
                print()
                count+=1
                found=True
            if found==False:
                print(' no data fond')
        except Exception as e:
            print('Error viewing books:', e)

    def search_books(self):
        try:
            print('1.search by book name\n2.search by auther')
            sear=int(input('enter your choice:'))
            sread=self.see()
            count=1
            found=False
            if sear==1:
                name=input('enter book name:')
                for i in sread:
                    time.sleep(0.5)
                    if i['title'].lower().strip() == name.lower().strip():
                        print(count)
                        print(f"title         :{i['title']}")
                        print(f"Author name   :{i['Auther name']}")
                        print(f"PUblish date  :{i['Publish date']}")
                        print(f"category      :{i['category']}")
                        print(f"Book id       :{i['book id']}")
                        print(f'states        :{i['states']}')
                        print()
                        count+=1
                        found=True
                if found==False:
                    print(' no data fond')
            elif sear==2:
                auther=input('enter auther name:')
                for i in sread:
                    time.sleep(0.5)
                    if auther.lower() in i['Auther name'].lower().strip():
                        print(count)
                        print(f"title         :{i['title']}")
                        print(f"Author name   :{i['Auther name']}")
                        print(f"PUblish date  :{i['Publish date']}")
                        print(f"category      :{i['category']}")
                        print(f"Book id       :{i['book id']}")
                        print(f'states        :{i['states']}')
                        print()
                        count+=1
                        found=True
                if found==False:
                    print(' no data fond')
            else:
                print('enter valid choice')
        except (ValueError, Exception) as e:
            print('Error searching books:', e)

    def del_books(self):
        try:
            sread=self.see()
            del_name=input('ener book name to remove:')
            found=False
            data=[]
            for i in sread:
                if del_name.lower().strip()==i['title'].lower().strip():
                    found=True
                else:
                    data.append(i)
            if found:
                with open('book.csv',"w",newline='',encoding='utf-8')as file:
                    write=csv.DictWriter(file,fieldnames=['book id','title','Auther name','category','Publish date','states'])
                    write.writeheader()
                    write.writerows(data)
                    print('\n data is removed \n')
            else:
                print('not found the name enter again')
        except (OSError, csv.Error, Exception) as e:
            print('Error deleting book:', e)

class member:
    def add_members(self):
        try:
            mid=input('enter members id:')
            name=input('enter member name:')
            age=int(input('enter member age:'))
            email=input('enter members email:')
            phone=input('enter members phone number:')
            now=datetime.now().strftime('%Y-%m-%d')
            path=Path('members.csv')
            path.touch(exist_ok=True)
            if age>0:
                a=input('enter yes to conform else enter no to exit :')
                if a.lower().strip()=='yes':
                    with open('members.csv','a+',newline="",encoding='utf-8')as file:
                        write=csv.DictWriter(file,fieldnames=['ID','name','age','email','phone no','join_date'])
                        data={'ID':mid,"name":name,'age':age,'email':email,'phone no':phone,'join_date':now}
                        if os.path.getsize('members.csv')==0:
                            write.writeheader()
                            write.writerow(data)
                            print('\n members data is added \n')
                        else:
                            file.seek(0)
                            found=True
                            read=csv.DictReader(file)
                            for i in read:
                                if i['ID'].lower().strip()==mid.lower().strip():
                                    found=False
                            if found:
                                write.writerow(data)
                                print('\n members data is added \n')
                            else:
                                print('id already exists enter another id')
                else:
                    print('exited')
                    return
            else:
                print('invalid age enter again ')
        except (ValueError, OSError, csv.Error, Exception) as e:
            print('Error adding member:', e)
    
    def see_members(self):
        try:
            found=True
            path=Path('members.csv')
            if not path.exists():
                print('file not found first add data then you can see the data')
                found=False
            if os.path.getsize('members.csv')==0:
                print('file is empty')
                found=False
            if found==True:    
                with open('members.csv','r',newline='',encoding='utf-8')as file:
                    read=csv.DictReader(file)
                    return list(read)
        except (OSError, csv.Error) as e:
            print('Error reading product data:', e)
            return []
        
    def view_members(self):
        try:
            read=self.see_members()
            count=1
            for i in read:
                time.sleep(0.5)
                print(f'\n{count}')
                print(f'members id          :{i["ID"]}')
                print(f"members name        :{i['name']}")
                print(f"member age          :{i['age']}")
                print(f"member email        :{i['email']}")
                print(f"member phone number :{i['phone no']}")
                print(f"joing date          :{i['join_date']}")
                count+=1
        except Exception as e:
            print('Error viewing members:', e)

    def search_member(self):
        try:
            read=self.see_members()
            id=input('enter member id to search:')
            found=False
            for i in read:
                if i['ID'].lower().strip()==id.lower().strip():
                    print(f'members id          :{i["ID"]}')
                    print(f"members name        :{i['name']}")
                    print(f"member age          :{i['age']}")
                    print(f"member email        :{i['email']}")
                    print(f"member phone number :{i['phone no']}")
                    print(f"joing date          :{i['join_date']}")
                    found=True
            if found==False:
                print('id not found enter again')
        except Exception as e:
            print('Error searching member:', e)

    def remove_member(self):
        try:
            rid=input('enter member id to remove:')
            read=self.see_members()
            data=[]
            found=False
            for i in read:
                if i['ID'].lower().strip()==rid.lower().strip():
                    found=True
                else:
                    data.append(i)
            if found:
                with open('members.csv',"w",newline='',encoding='utf-8')as file:
                    write=csv.DictWriter(file,fieldnames=['ID','name','age','email','phone no','join_date'])
                    write.writeheader()
                    write.writerows(data)
                    print('\n Member is removed \n')
            else:
                print('id not found enter again')
        except (OSError, csv.Error, Exception) as e:
            print('Error removing member:', e)

class borrow(books,member):
    def borrow_books(self):
        try:
            book=self.see()
            member_data=self.see_members()
            member_id=input('enter member id:')
            book_name=input('enter book name:')
            found_member=False
            found_book=False
            ava=False
            for i in member_data:
                if member_id.lower().strip()==i['ID'].lower().strip():
                    found_member=True
            for j in book:
                if j['title'].lower().strip()==book_name.lower().strip():
                    found_book=True
                    if j['states']=='Available':
                        ava=True
            if found_book==False:
                print('book not found enter another book name')
            elif found_member==False:
                print('member id is not founder ')
            elif ava==False:
                print('book is not Available enter antoer book name')
            else:
                bdata=[]
                for s in book:
                    if s['title'].lower().strip()==book_name.lower().strip():                
                        s['states']='Borrowed'
                    bdata.append(s)

                path=Path('borrow.csv')
                path.touch(exist_ok=True)
                tid=1000
                now=datetime.now().strftime('%Y-%m-%d')

                with open('borrow.csv',"a+",newline='',encoding='utf-8')as file:
                    write=csv.DictWriter(file,fieldnames=['Transaction ID','members id','book_name','states','date'])
                    if os.path.getsize('borrow.csv')==0:
                        data={'Transaction ID':tid,'members id':member_id,'book_name':book_name,'states':'Borrowed','date':now}
                        write.writeheader()
                        write.writerow(data)
                        print('\n borrow data is added \n')

                    else:
                        file.seek(0)
                        reader=csv.DictReader(file) 
                        for row in reader:
                            while int(row["Transaction ID"])==tid:
                                tid+=1
                        data={'Transaction ID':tid,'members id':member_id,'book_name':book_name,'states':'Borrowed','date':now}
                        write.writerow(data)
                        print('\n borrow data is added \n')

                with open('book.csv',"w",newline='',encoding='utf-8')as file:
                    write=csv.DictWriter(file,fieldnames=['book id','title','Auther name','category','Publish date','states'])
                    write.writeheader()
                    write.writerows(bdata)
                    print('\n book data is updeted \n')
        except (OSError, csv.Error, Exception) as e:
            print('Error borrowing book:', e)

    def see_borrow(self):
        try:
            found=True
            path=Path('borrow.csv')
            if not path.exists():
                print('file not found first add data then you can see the data')
                found=False
            if os.path.getsize('borrow.csv')==0:
                print('file is empty')
                found=False
            if found==True:    
                with open('borrow.csv','r',newline='',encoding='utf-8')as file:
                    read=csv.DictReader(file)
                    return list(read)
        except (OSError, csv.Error) as e:
            print('Error reading product data:', e)
            return []
        

    def return_book(self):
        try:
            mid=input('enter member id :')
            bname=input('enter book name :')
            read=self.see_borrow()
            member_found=False
            book_found=False
            ave=False
            for i in read:
                if mid.lower().strip()==i['members id'].lower().strip():
                    member_found=True
                    if i['book_name'].lower().strip()==bname.lower().strip():
                        book_found=True
                        if i['states']=='Borrowed':
                            ave=True
            if member_found==False:
                print('member id not found enter again')
            elif book_found==False:
                print('book name not found')
            elif ave==False:
                print('book is already Returned')
            else:
                data=[]
                book_data=[]
                book_read=self.see()
                time=datetime.now().strftime('%Y-%m-%d')

                for r in read:
                    if r['members id'].lower().strip()==mid.lower().strip():
                        r['states']='Returned'
                        r['date']=time
                    data.append(r)

                for a in book_read:
                    if a['title'].lower().strip()==bname.lower().strip():
                        a['states']='Available'
                    book_data.append(a)

                with open('book.csv',"w",newline='',encoding='utf-8')as file:
                    write=csv.DictWriter(file,fieldnames=['book id','title','Auther name','category','Publish date','states'])
                    write.writeheader()
                    write.writerows(book_data)
                    print('\n book data is updated \n')

                with open('borrow.csv',"w",newline='',encoding='utf-8')as file:
                        write=csv.DictWriter(file,fieldnames=['Transaction ID','members id','book_name','states','date'])                
                        write.writeheader()
                        write.writerows(data)
                        print('\n borrow data is updated \n')
        except (OSError, csv.Error, Exception) as e:
            print('Error returning book:', e)

    def borrow_history(self):
        try:
            read=self.see_borrow()
            for i in read:
                time.sleep(0.5)
                print(f"Transaction ID  :{i['Transaction ID']}")
                print(f"members id      :{i['members id']}")
                print(f"book_name       :{i['book_name']}")
                print(f"states          :{i['states']}")
                print(f"date            :{i['date']}")
                print()
        except (OSError, csv.Error, Exception) as e:
            print('Error showing borrow book:', e)

    def current_borrow_history(self):
        try:
            read=self.see_borrow()
            for i in read:
                if i['states']=='Borrowed':
                    time.sleep(0.5)
                    print(f"Transaction ID  :{i['Transaction ID']}")
                    print(f"members id      :{i['members id']}")
                    print(f"book_name       :{i['book_name']}")
                    print(f"states          :{i['states']}")
                    print(f"date            :{i['date']}")
                    print()
        except Exception as e:
            print('Error showing current borrowings:', e)

class report(borrow):
    def statistics(self):
        try:
            book_data=self.see()
            borrow_data=self.see_borrow()
            member_data=self.see_members()
            total_books=0
            total_ava=0
            total_bor=0
            total_members=0
            total_trans=0
            active_bor=0
            total_returned=0
            for i in book_data:
                if i['states']=='Borrowed':
                    total_bor+=1
                elif i['states']=='Available':
                    total_ava+=1
                total_books+=1
            for i in member_data:
                total_members+=1
            for i in borrow_data:
                if  i['states']=='Borrowed':
                    active_bor+=1
                elif i['states']=='Returned':
                    total_returned+=1
                total_trans+=1
            time.sleep(0.2)
            print('\n========== LIBRARY STATISTICS ==========')
            print()
            print('BOOK STATISTICS')
            print()
            print('total books                  :',total_books)
            print('total borrowed boods         :',total_bor)
            print('total available              :',total_ava)
            print()       
            print('MEMBER STATISTICS')       
            print()       
            print('total members                :',total_members)
            print()
            print('BORROWING STATISTICS')
            print()
            print('total active borrowing books :',active_bor)
            print('total returned books         :',total_returned)
            print('total transactions           :',total_trans)
            print('\n=========================================')
        except Exception as e:
            print('Error generating statistics:', e)

    def available(self):
        try:
            read=self.see()
            for i in read:
                if i['states']=='Available':
                    time.sleep(0.2)
                    print(f"book name      :{i['title']}")
                    print(f"book category  :{i['category']}")
                    print()
        except Exception as e:
            print('Error listing available books:', e)

while True:
    try:
        time.sleep(0.5)
        print('========================================')
        print('       SMART LIBRARY MANAGEMENT SYSTEM')
        print('========================================')
        print('')
        print('          BOOK MANAGEMENT')
        print('1.  Search Books Online (API)')
        print('2.  View All Library Books')
        print('3.  Search Book in Library')
        print('4.  Remove Book')
        print('')
        print('         MEMBER MANAGEMENT')
        print('5.  Register New Member')
        print('6.  View All Members')
        print('7.  Search Member')
        print('8.  Remove Member')
        print('')
        print('       BORROWING MANAGEMENT')
        print('9.  Borrow Book')
        print('10. Return Book')
        print('11. View Borrowing History')
        print('12. View Currently Borrowed Books')
        print('')
        print('              REPORTS')
        print('13. Library Statistics')
        print('14. Available Books by Category')
        print('')
        print('0. Exit')
        print('')
        print('========================================')
        choice=int(input('Enter your choice:'))
        print('========================================')
        if choice==0:
            break
        elif choice==1:
            name=input('enter book or topic name to search:')
            books().search_api(name)
        elif choice==2:
            books().view_books()
        elif choice==3:
            books().search_books()
        elif choice==4:
            books().del_books()
        elif choice==5:
            member().add_members()
        elif choice==6:
            member().view_members()
        elif choice==7:
            member().search_member()
        elif choice==8:
            member().remove_member()
        elif choice==9:
            borrow().borrow_books()
        elif choice==10:
            borrow().return_book()
        elif choice==11:
            borrow().borrow_history()
        elif choice==12:
            borrow().current_borrow_history()
        elif choice==13:
            report().statistics()
        elif choice==14:
            report().available()
        else:
            print('invalid coice enter again')

    except ValueError:
        print('Please enter a valid number.')
    except Exception as e:
        print('Unexpected error in main loop:', e)       