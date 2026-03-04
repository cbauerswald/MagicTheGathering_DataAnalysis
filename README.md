This code uses card data from [17Lands public datasets](https://www.17lands.com/public_datasets) to build out 2 databases using PostgreSQL: cards and characters.

Characters are determined from cards that have the format: "[Name], [Tag]". 

Gender is determined by scraping MTG or other fan wiki's and determining the most commonly used pronounds. Any characters for whom this method fails are determined to be unknown gender. Many characters from recent multiverse sets are not on the MTG wiki, so they are left as unknown.

Obviously, this gap leaves the data imperfect and incomplete, but I determined that it was sufficient here because:

(1) this is for fun, 

(2) there are hundreds of characters for whom this does work,  

(3) the only bias entered into the data by this methodology is older characters being more likely to have genders, and

(4) Any more manual method would be very time consuming and introduce my own personal bias and assumptions based on character names and appearances. 
