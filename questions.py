#Once finsihed, use AI to go back and make sure every answers is used exactly once + 
# Renumber questions, as some got deleted + 
# Make a list of all the One-in-a-Krillions +
# Add custom text for each of the one-in-a-rudolphs +
# Fix any syntax issues

ANSWER_CATEGORIES = [
    {
        "id": "santa",
        "name": "Santa",
        "points": 10,
        "message": "The answer everyone blurts out.",
    },
    {
        "id": "christmas-tree",
        "name": "Christmas Tree",
        "points": 15,
        "message": "The second thing everyone thinks of.",
    },
    {
        "id": "christmas-wreath",
        "name": "Christmas Wreath",
        "points": 30,
        "message": "A known answer, but not one you automatically say.",
    },
    {
        "id": "christmas-candle",
        "name": "Christmas Candle",
        "points": 60,
        "message": "Now this is some good knowledge.",
    },
    {
        "id": "christmas-tree-topper",
        "name": "Christmas Tree Topper",
        "points": 85,
        "message": "You are smart, did you know that?",
    },
    {
        "id": "one-in-a-rudolph",
        "name": "One in a Rudolph",
        "points": 100,
        "message": "Rudolph was created in 1939 for a Montgomery Ward promotional booklet.",
    },
]

DEFAULT_ANSWER_CATEGORY = "santa"

QUESTIONS = [
    {
        "id": 1, #Complete
        "question": "Name one of Santa's reindeer",
        "answers": [
            "Dasher", "Dancer", "Prancer", "Vixen", "Comet", "Cupid", "Donner", "Blitzen", "Rudolph",
        ],
        "answer_categories": {
            "santa": ["Rudolph"],
            "christmas-tree": ["Dasher", "Dancer"],
            "christmas-wreath": ["Prancer", "Donner"],
            "christmas-candle": ["Blitzen", "Comet"],
            "christmas-tree-topper": ["Cupid"],
            "one-in-a-rudolph": ["Vixen"],
        },
        "points": 10,
    },
    {
        "id": 2, #Complete
        "question": "Name something you leave out for Santa or St. Nicholas",
        "answers": [
            "Cookies", "Milk", "Carrots", "Letter", "Mince pie", "Brandy", "Alcohol", "Shoes", "Porridge", "Biscuits",
            "Sherry", "Whiskey", "Beer", "Wine", "Guinness", "Rum", "Hot chocolate", "Cocoa", "Tea", "Coffee",
            "Water", "Eggnog", "Hay", "Oats", "Apples", "Sugar cubes", "Cake", "Brownies", "Fruitcake", "Gingerbread",
            "Candy canes", "Cheese", "Pie", "Thank-you note", "Wish list", "Boots",
        ],
        "answer_categories": {
            "santa": ["Cookies", "Milk", "Shoes", "Boots"],
            "christmas-tree": ["Carrots", "Hay", "Oats", "Apples", "Sugar cubes", "Porridge", "Biscuits"],
            "christmas-wreath": ["Hot chocolate", "Cocoa", "Tea", "Coffee", "Water", "Eggnog"],
            "christmas-candle": ["Alcohol", "Brandy", "Sherry", "Whiskey", "Beer", "Wine", "Guinness", "Rum"],
            "christmas-tree-topper": ["Letter", "Thank-you note", "Wish list", "Brownies", "Cake", "Fruitcake", "Gingerbread", "Candy canes", "Cheese", "Pie"],
            "one-in-a-rudolph": ["Mince pie"],
        },
        "points": 10,
    },
    {
        "id": 3, #Complete
        "question": "Name a religion that does not celebrate Christmas",
        "answers": [
            "Judaism", "Islam", "Buddhism", "Hinduism", "Sikhism", "Scientology", "Jainism",
            "Zoroastrianism", "Baha'i Faith", "Shinto", "Taoism", "Confucianism", "Rastafari", "Wicca", "Satanism",
            "Atheism", "Quakerism", "Christadelphians", "Hare Krishna", "Druze", "Yazidism", "Mandaeism",
            "Samaritanism", "Falun Gong", "Tenrikyo", "Paganism", "Jewish"
        ],
        "answer_categories": {
            "santa": ["Judaism", "Jewish"],
            "christmas-tree": ["Islam", "Paganism", "Atheism"],
            "christmas-wreath": ["Buddhism"],
            "christmas-candle": ["Hinduism"],
            "christmas-tree-topper": ["Sikhism", "Jainism", "Zoroastrianism", "Baha'i Faith", "Shinto", "Taoism", "Confucianism", "Rastafari", "Wicca", "Satanism", "Atheism", "Quakerism", "Christadelphians", "Hare Krishna", "Druze", "Yazidism", "Mandaeism", "Samaritanism", "Falun Gong", "Tenrikyo"],
            "one-in-a-rudolph": ["Scientology"],
        },
        "points": 10,
    },
    {
        "id": 4, #Complete
        "question": "Name a Christmas song",
        "answers": [
            "Jingle Bells", "Silent Night", "We Wish You a Merry Christmas", "Deck the Halls", "O Holy Night", "Carol of the Bells",
            "All I Want for Christmas Is You", "Rudolph the Red-Nosed Reindeer", "White Christmas", "Jingle Bell Rock",
            "Last Christmas", "Let It Snow", "Santa Claus Is Comin' to Town", "Frosty the Snowman", "The Christmas Song",
            "Rockin' Around the Christmas Tree", "Feliz Navidad", "Joy to the World", "Hark! The Herald Angels Sing",
            "O Come All Ye Faithful", "Away in a Manger", "The First Noel", "O Christmas Tree", "The Little Drummer Boy",
            "It's Beginning to Look a Lot Like Christmas", "Have Yourself a Merry Little Christmas", "Winter Wonderland",
            "Sleigh Ride", "Blue Christmas", "Santa Baby", "Silver Bells", "Do They Know It's Christmas?",
            "Wonderful Christmastime", "Run Rudolph Run", "I'll Be Home for Christmas", "A Holly Jolly Christmas",
            "Fairytale of New York", "Mistletoe", "It's the Most Wonderful Time of the Year", "God Rest Ye Merry Gentlemen", "O Come, O Come, Emmanuel",
            "You're a Mean One, Mr. Grinch", "Happy Xmas", "War is Over", "The Twelve Days of Christmas", "Angels We Have Heard on High", "We Three Kings", 
            "Little Town of Bethlehem", "What Child Is This?", "Santa Tell Me", "Mary, Did You Know", "Grandma got Ran Over By a Reindeer",
        ],
        "answer_categories": {
            "santa": ["Jingle Bells", "Silent Night", "We Wish You a Merry Christmas", "Deck the Halls", "O Holy Night", "All I want for Christmas is You",
                      "Rudolph the Red-Nosed Reindeer", "White Christmas", "Jingle Bell Rock", "Last Christmas", "Let It Snow", "Santa Claus Is Comin' to Town"],
            "christmas-tree": ["Feliz Navidad"],
            "christmas-wreath": ["Joy to the World", "Hark! The Herald Angels Sing", "O Come All Ye Faithful", "Away in a Manger", "The First Noel", "O Christmas Tree"],
            "christmas-candle": ["Carol of the Bells", "The Little Drummer Boy", "It's Beginning to Look a Lot Like Christmas", "Have Yourself a Merry Little Christmas"],
            "christmas-tree-topper": ["Winter Wonderland", "Sleigh Ride", "Blue Christmas", "Santa Baby", "Silver Bells", "Do They Know It's Christmas?", "Wonderful Christmastime", "Run Rudolph Run", "I'll Be Home for Christmas", "A Holly Jolly Christmas", "Fairytale of New York", "Mistletoe", "It's the Most Wonderful Time of the Year", "God Rest Ye Merry Gentlemen", "O Come, O Come, Emmanuel", "You're a Mean One, Mr. Grinch", "The Twelve Days of Christmas", "Angels We Have Heard on High", "We Three Kings", "Little Town of Bethlehem", "What Child Is This?", "Santa Tell Me", "Mary, Did You Know", "Grandma Got Ran Over By a Reindeer"],
            "one-in-a-rudolph": ["Happy Xmas", "War is Over"],
        },
        "points": 10,
    },
    {
        "id": 5, #Complete
        "question": "Name a Christmas dessert",
        "answers": [
            "Gingerbread", "Pudding", "Fruitcake", "Yule log", "Panettone", "Pie"
            "Peppermint bark", "Fudge", "Cookies", "Cheesecake", "Trifle", "Stollen", "Bûche de Noël",
            "Lebkuchen", "Pfefernusse", "Shortbread", "Snickerdoodles",
            "Rum balls", "Chocolate truffles", "Toffee", "Buckeyes", "Candy canes", "Cinnamon rolls", "Brownies",
            "Red velvet cake", "Pavlova", "Turrón", "Polvorones", "Panforte", "Rum cake",
        ],
        "answer_categories": {
            "santa": ["Gingerbread", "Cookies", "Pie"],
            "christmas-tree": ["Pudding", "Brownies"],
            "christmas-wreath": ["Fruitcake", "Cheesecake", "Red velvet cake"],
            "christmas-candle": ["Yule log", "Peppermint bark", "Fudge", "Shortbread", "Cinnamon rolls", "Candy canes"],
            "christmas-tree-topper": ["Panettone", "Trifle", "Stollen", "Buche de Noel", "Lebkuchen", "Pfefernusse", "Snickerdoodles", "Rum balls", "Chocolate Truffles", "Toffee, Buckeyes", "Pavlova", "Turron", "Polvorones", "Panforte"],
            "one-in-a-rudolph": ["Rum cake"],
        },
        "points": 10,
    },
    {
        "id": 6, #Complete
        "question": "Name a Christmas movie",
        "answers": [
            "Home Alone", "Elf", "The Grinch", "Grinch", "A Christmas Story", "It's a Wonderful Life", "Klaus",
            "Home Alone 2", "The Polar Express", "Love Actually", "Miracle on 34th Street", "White Christmas",
            "National Lampoon's Christmas Vacation", "The Santa Clause", "The Nightmare Before Christmas",
            "Charlie Brown Christmas", "Rudolph the Red-Nosed Reindeer", "Frosty the Snowman", "The Muppet Christmas Carol",
            "A Christmas Carol", "Scrooged", "Die Hard", "Jingle All the Way", "Bad Santa", "The Holiday", "Fred Claus",
            "Arthur Christmas", "Christmas with the Kranks", "The Family Stone", "Trading Places", "Gremlins", "Krampus",
            "Mickey's Christmas Carol", "The Christmas Chronicles", "A Christmas Prince", "Last Christmas",
            "Happiest Season", "Violent Night", "The Bishop's Wife", "Four Christmases", "The Star" 
        ],
        "answer_categories": {
            "santa": ["Elf", "The Grinch", "Grinch", "Charlie Brown Christmas", "Frosty the Snowman", "Rudolph the Red-Nosed Reindeer"],
            "christmas-tree": ["Home Alone", "Home Alone 2", "Die Hard"],
            "christmas-wreath": ["Polar Express", "It's a Wonderful Life", "Klaus", "Love Actually", "A Christmas Story", "Miracle on 34th Street"],
            "christmas-candle": ["White Christmas", "National Lampoon's Christmas Vacation", "The Santa Clause", "The Nightmare Before Christmas", "A Christmas Carol", "Scrooged"],
            "christmas-tree-topper": ["Jingle All the Way", "Bad Santa", "The Holiday", "Fred Claus", "Arthur Christmas", "Christmas with the Kranks", "The Family Stone", "Trading Places", "Gremlins", "Krampus", "Mickey's Christmas Carol", "The Christmas Chronicles", "A Christmas Prince", "Last Christmas", "Happiest Season", "Violent Night", "The Bishop's Wife", "Four Christmases"],
            "one-in-a-rudolph": ["The Star"],
        },
        "points": 10,
    },
    {
        "id": 7, #Complete
        "question": "Name a Christmas-related or Christmas-overlapping holiday",
        "answers": [
            "Christmas Eve", "Boxing Day", "St. Nicholas Day", "Epiphany", "Three Kings Day", "Orthodox Christmas", "Hanukkah", "Kwanzaa", "Orthodox Christmas Eve",
            "Advent", "Yule", "Saturnalia",
            "St. Stephen's Day", "Twelfth Night", "Las Posadas", "Nochebuena", "Festivus", "Krampusnacht",
            "St. Lucia's Day", "Feast of the Holy Innocents", "Wren Day", "Dia de los Reyes",
            "Sinterklaas", "Midwinter", "Feast of the Immaculate Conception",
        ],
        "answer_categories": {
            "santa": ["Christmas Eve"],
            "christmas-tree": ["Feast of the Immaculate Conception", "Advent"],
            "christmas-wreath": ["St. Nicholas Day", "Epiphany", "Three Kings Day", "Orthodox Christmas", "Hanukkah", "Kwanzaa", "Orthodox Christmas Eve"],
            "christmas-candle": ["Boxing Day", "St. Stephen's Day", "Yule", "Twelfth Night", "Las Posadas", "Nochebuena", "Festivus", "Krampusnacht"],
            "christmas-tree-topper": ["St. Lucia's Day", "Feast of the Holy Innocents", "Wren Day", "Dia de los Reyes", "Sinterklaas", "Midwinter"],
            "one-in-a-rudolph": ["Saturnalia"],
        },
        "points": 10,
    },
    {
        "id": 8, #Complete
        "question": "Name something present in the Nativity scene",
        "answers": [
            "Jesus", "Baby Jesus", "Mary", "Joseph", "Manger", "Shepherds", "Wise men", "Angels", "Donkey", "Ox", "Camel", "Sheep", "Lambs", "Goats", "Gold", "Frankincense", "Myrrh", "Star of Bethlehem",
            "Stable", "Hay", "Straw", "Cow", "Cattle", "Magi", "Three Kings", "Three Wise Men", "Star", "Angel",
            "Crib", "Trough", "Heavenly Host"
            "Shepherd's staff", "Gifts",
        ],
        "answer_categories": {
            "santa": ["Jesus", "Baby Jesus", "Mary", "Joseph"],
            "christmas-tree": ["Manger", "Shepherds", "Wise men", "Three kings", "Three Wise Men", "Angels"],
            "christmas-wreath": ["Donkey", "Ox", "Camel", "Sheep", "Lambs", "Goats", "Star of Bethlehem", "Star"],
            "christmas-candle": ["Gold", "Frankincense", "Myrrh", "Gift"],
            "christmas-tree-topper": ["Stable", "Hay", "Straw", "Cow", "Cattle", "Magi", "Crib", "Trough", "Shepherd's staff"],
            "one-in-a-rudolph": ["Heavenly Host"],
        },
        "points": 10,
    },
    {
        "id": 10, #Complete
        "question": "Name a Christmas tree decoration",
        "answers": [
            "Lights", "Ornaments", "Star", "Tinsel", "Angel",
            "Baubles", "Garland", "Ribbon", "Bows", "Candy canes", "Beads",
            "Paper chains", "Snowflakes", "Icicles", "Pinecones", "Bells", "Glass balls",
            "Gingerbread men", "Tree topper", "Candles", "Lanturns",
            "Flocking", "Fake snow", "Nutcrackers", "Mini presents", "Christmas pickle",
            "Birds", "Glitter", "Dried orange slices", "Snowmen", "Teddy bears",
        ],
        "answer_categories": {
            "santa": ["Lights", "Ornaments", "Star"],
            "christmas-tree": ["Garland"],
            "christmas-wreath": ["Tinsel", "Angel", "Baubles"],
            "christmas-candle": ["Ribbon", "Bows", "Candy canes", "Beads", "Paper chains", "Snowflakes", "Icicles", "Pinecones", "Bells", "Glass balls", "Gingerbread men", "Tree topper", "Candles", "Lanturns"],
            "christmas-tree-topper": ["Flocking", "Fake snow", "Nutcrackers", "Mini presents", "Birds", "Glitter", "Dried orange slices", "Snowmen", "Teddy bears"],
            "one-in-a-rudolph": ["Christmas Pickle"],
        },
        "points": 10,
    },
    {
        "id": 11, #Complete
        "question": "Name a character from Elf",
        "answers": [
            "Buddy", "Jovie", "Walter Hobbs", "Michael Hobbs", "Emily Hobbs", "Papa Elf", "Ming Ming", "Pom Pom", "Foom Foom", "Leon the Snowman",
            "Santa Claus", "Miles Finch", "Deb", "Eugene", "Mr. Greenway", "Mr. Narwhal", "Arctic Puffin", "Polar Bear", "baby Walrus", "Elf Teacher", "Cobbler Elf"
            "Miles Finch", "Gimbels Manager", "Gimbels Santa", "Doctor", "Perfume Clerk", "Mr. Greenway", "Elves"
        ],
        "answer_categories": {
            "santa": ["Buddy", "Jovie", "Santa Claus"],
            "christmas-tree": ["Elves"],
            "christmas-wreath": ["Walter Hobbs", "Michael Hobbs", "Emily Hobbs", "Papa Elf"],
            "christmas-candle": ["Ming Ming", "Pom Pom", "Foom Foom", "Leon the Snowman", "Miles Finch", "Deb", "Eugene"],
            "christmas-tree-topper": ["Arctic Puffin", "Polar Bear", "baby Walrus", "Elf Teacher", "Cobbler Elf", "Miles Finch", "Gimbels Manager", "Gimbels Santa", "Doctor", "Perfume Clerk", "Mr. Greenway"],
            "one-in-a-rudolph": ["Mr. Narwhal"],
        },
        "points": 10,
    },
    {
        "id": 12, #Complete
        "question": "Name a character from The Grinch (any version + Don't add Who onto the end of answers)",
        "answers": [
            "The Grinch", "Grinch", "Max", "Cindy Lou", "Martha May Whovier", "Mayor Augustus MayWho", "Fred",
            "Betty Lou", "Lou Lou", "Whobris", "Donna Lou", "Mr. Bricklebaum", "Young Grinch", "Ted", "Groopert",
            "Clarnella", "Rose", "Drew Lou", "Stu Lou", "Miss Rue", "Mayor McGerkle", "Buster", "Bean", 
            "Ozzy", "Axl", "Izzy", "Sam",
        ],
        "answer_categories": {
            "santa": ["The Grinch", "Grinch", "Cindy Lou"],
            "christmas-tree": ["Max"],
            "christmas-wreath": ["Fred"],
            "christmas-candle": ["Martha May Whovier", "Mayor Augustus MayWho", "Betty Lou", "Lou Lou", "Whobris", "Donna Lou", "Mr. Bricklebaum", "Young Grinch", "Ted", "Groopert"],
            "christmas-tree-topper": ["Clarnella", "Rose", "Drew Lou", "Stu Lou", "Miss Rue", "Mayor McGerkle", "Buster", "Bean", "Ozzy", "Izzy", "Sam"],
            "one-in-a-rudolph": ["Axl"],
        },
        "points": 10,
    },
    {
        "id": 13, #Answers need to be gone through, casue rn there are specific toys instead of just "toys"
        "question": "Name something you find under a Christmas tree",
        "answers": [
            "Presents", "A tree skirt", "Gift bags", "Boxes", "Wrapping paper", "A train set",
            "Gifts", "Packages", "Wrapped gifts", "Bows", "Ribbons", "Toys", "Cat", "Dog", "Cookies", "Nutcracker",
            "Candy canes", "Nativity scene", "Pine needles", "Tree stand", "Water", "Extension cord",
            "Christmas village", "Fake snow", "Blanket", "Teddy bears", "Gift tags", "Envelopes", "Gift cards",
            "Letters to Santa", "Slippers", "Ornaments", "Santa figurine",
        ],
        "answer_categories": {
            "santa": ["Presents"],
            "christmas-tree": ["A tree skirt"],
            "christmas-wreath": ["Gift bags"],
            "christmas-candle": ["Boxes"],
            "christmas-tree-topper": ["Wrapping paper"],
            "one-in-a-rudolph": ["A train set"],
        },
        "points": 10,
    },
    {
        "id": 14, #Need to check legitamcy of answers
        "question": "Name a Christmas drink",
        "answers": [
            "Eggnog", "Hot chocolate", "Apple cider", "Mulled wine", "Peppermint mocha", "Wassail",
            "Hot cocoa", "Hot toddy", "Spiced cider", "Hot buttered rum", "Champagne", "Sherry", "Port", "Glühwein",
            "Baileys", "Irish coffee", "Cranberry juice", "Cranberry spritzer", "Coquito", "Ponche navideño",
            "Tom and Jerry", "Poinsettia cocktail", "Snowball", "Whiskey", "Brandy", "Rum punch", "Punch",
            "Sparkling cider", "Gingerbread latte", "White Russian", "Candy cane martini", "Tea", "Spiced tea",
            "Sangria", "Peppermint hot chocolate", "Eggnog latte", "Spiked eggnog", "Cider", "Mulled cider",
        ],
        "answer_categories": {
            "santa": ["Eggnog"],
            "christmas-tree": ["Hot chocolate"],
            "christmas-wreath": ["Apple cider"],
            "christmas-candle": ["Mulled wine"],
            "christmas-tree-topper": ["Peppermint mocha"],
            "one-in-a-rudolph": ["Wassail"],
        },
        "points": 10,
    },
    {
        "id": 16, #Need to check legitamcy of answers
        "question": "Name a stocking stuffer",
        "answers": [
            "Candy", "Socks", "Toys", "Chocolate", "An orange", "Gift card",
            "Candy canes", "Lip balm", "Gum", "Mints", "Nuts", "Walnuts", "Hand warmers", "Hot chocolate packets",
            "Playing cards", "Puzzles", "Stickers", "Coloring books", "Crayons", "Toothbrush", "Hair ties",
            "Bath bombs", "Nail polish", "Lotion", "Keychain", "Phone charger", "Earbuds", "Batteries", "Coal",
            "Chocolate coins", "Money", "Scratch-off tickets", "Ornament", "Apple", "Tangerine", "Slime",
            "Bouncy balls", "Trading cards", "Lottery tickets", "Snacks", "Toiletries", "Jewelry"
        ],
        "answer_categories": {
            "santa": ["Candy"],
            "christmas-tree": ["Socks"],
            "christmas-wreath": ["Small toys"],
            "christmas-candle": ["Chocolate"],
            "christmas-tree-topper": ["An orange"],
            "one-in-a-rudolph": ["Gift card"],
        },
        "points": 10,
    },
    {
        "id": 17, #Need to check legitamcy of answers -> Trace each back to a source
        "question": "Name a plant associated with Christmas",
        "answers": [
            "Christmas tree", "Poinsettia", "Holly", "Mistletoe", "Ivy", "Amaryllis",
            "Pine tree", "Fir tree", "Spruce", "Evergreen", "Cedar", "Rosemary", "Christmas cactus", "Paperwhites",
            "Cyclamen", "Christmas rose", "Cranberry", "Winterberry", "Laurel", "Boxwood", "Eucalyptus",
            "Norfolk Island pine", "Frankincense", "Myrrh", "Cinnamon", "Juniper", "Pine", "Fir",
        ],
        "answer_categories": {
            "santa": ["Christmas tree"],
            "christmas-tree": ["Poinsettia"],
            "christmas-wreath": ["Holly"],
            "christmas-candle": ["Mistletoe"],
            "christmas-tree-topper": ["Ivy"],
            "one-in-a-rudolph": ["Amaryllis"],
        },
        "points": 10,
    },
    {
        "id": 19, #Needs new answers
        "question": "Name a category of gifts you receive at Christmas (Jewelry, for example)",
        "answers": [
            "Toy", "Book", "Clothes", "Electronics", "Perfume", "Concert tickets",
            "Jewelry", "Watch", "Video games", "Gift card", "Cash", "Phone", "Tablet", "Laptop", "Headphones",
            "Smartwatch", "Bike", "Sweater", "Socks", "Slippers", "Pajamas", "Scarf", "Gloves", "Candles", "Cologne",
            "Makeup", "Skincare", "Board game", "Puzzle", "LEGO", "Doll", "Action figure", "Stuffed animal",
            "Tools", "Cookware", "Coffee maker", "Wine", "Chocolate",
        ],
        "answer_categories": {
            "santa": ["Toy"],
            "christmas-tree": ["Book"],
            "christmas-wreath": ["Clothes"],
            "christmas-candle": ["Electronics"],
            "christmas-tree-topper": ["Perfume"],
            "one-in-a-rudolph": ["Concert tickets"],
        },
        "points": 10,
    },
    {
        "id": 20, #Need to check legitamcy of answers -> Trace each back to a source
        "question": "Name a Bucket-List Christmas travel destination",
        "answers": [
            "North Pole", "New York City", "Lapland", "Bethlehem", "Rovaniemi", "Strasbourg Christmas market",
            "Santa Claus Village", "Vienna", "Prague", "Nuremberg", "Cologne", "Munich", "Salzburg", "Dresden",
            "Copenhagen", "Tallinn", "Budapest", "Edinburgh", "London", "Paris", "Rome", "Vatican City", "Jerusalem",
            "Quebec City", "Montreal", "Disney World", "Disneyland", "Aspen", "Vermont", "Colorado", "Alaska",
            "Santa Claus, Indiana", "Chicago", "Gatlinburg", "Bavaria", "Switzerland", "Innsbruck", "Colmar", "Bruges",
        ],
        "answer_categories": {
            "santa": ["North Pole"],
            "christmas-tree": ["New York City"],
            "christmas-wreath": ["Lapland"],
            "christmas-candle": ["Bethlehem"],
            "christmas-tree-topper": ["Rovaniemi"],
            "one-in-a-rudolph": ["Strasbourg Christmas market"],
        },
        "points": 10,
    },
    {
        "id": 21, #Complete
        "question": "Name a country with unique Christmas tradition/celebration",
        "answers": [
            "Mexico", "Japan", "Sweden", "Philippines", "Iceland", "Norway",
            "Germany", "Austria", "Finland", "Denmark", "Netherlands", "Belgium", "France", "Italy", "Spain", "Portugal",
            "Poland", "Ukraine", "Russia", "Czech Republic", "Hungary", "Greece", "Ireland", "England", "Scotland",
            "Australia", "New Zealand", "South Africa", "Venezuela", "Guatemala", "Brazil", "Colombia", "Puerto Rico",
            "Ethiopia", "Lebanon", "India", "South Korea", "China", "Canada", "United States", "Georgia", "Armenia", "Peru"
            "Nicaragua", "Jamaica", "Trinidad and Tobago", "Guyana"
        ],
        "answer_categories": {
            "santa": ["United States", "Mexico", "Canada"],
            "christmas-tree": ["Japan", "Sweden", "Phillippines"],
            "christmas-wreath": ["Norway", "Germany", "Austria", "Finland", "Denmark", "Netherlands", "Belgium", "France", "Italy", "Spain", "Portugal"],
            "christmas-candle": ["Poland", "Ukraine", "Russia", "Czech Republic", "Hungary", "Greece", "Ireland", "England", "Scotland"],
            "christmas-tree-topper": ["Australia", "New Zealand", "South Africa", "Venezuela", "Guatemala", "Brazil", "Colombia", "Puerto Rico",
                        "Ethiopia", "Lebanon", "India", "South Korea", "China", "Georgia", "Armenia", "Peru"
                        "Nicaragua", "Jamaica", "Trinidad and Tobago", "Guyana"],
            "one-in-a-rudolph": ["Iceland"],
        },
        "points": 10,
    },
    {
        "id": 22, #Question could be to vague -> Reworded to be more specific
        "question": "Name something people dislike about Christmas",
        "answers": [
            "Crowded shops", "Spending money", "Holiday stress", "Travel", "Family arguments", "Post-Christmas cleanup",
            "Traffic", "Long lines", "Gift shopping", "Wrapping presents", "Taking down decorations", "Untangling lights",
            "Cold weather", "Early darkness", "Debt", "Commercialism", "Christmas music", "Decorations too early",
            "Cooking the meal", "Hosting", "Washing dishes", "In-laws", "Awkward family gatherings", "Loneliness",
            "Missing loved ones", "Grief", "Pressure to be happy", "Fake cheer", "Cleaning up wrapping paper",
            "Packaging waste", "Weight gain", "Overeating", "Hangovers", "Shipping delays", "Lost packages", "Stress"
            "Returning gifts", "Finding parking", "Buying gifts for everyone", "Unwanted gifts", "Seasonal depression",
        ],
        "answer_categories": {
            "santa": ["Crowded shops"],
            "christmas-tree": ["Spending money"],
            "christmas-wreath": ["Holiday stress"],
            "christmas-candle": ["Travel"],
            "christmas-tree-topper": ["Family arguments"],
            "one-in-a-rudolph": ["Post-Christmas cleanup"],
        },
        "points": 10,
    },
    {
        "id": 23, #Complete
        "question": "Name a gift from The 12 Days of Christmas",
        "answers": [
            "A partridge in a pear tree", "Two turtle doves", "Three French hens", "Five gold rings", "Five golden rings", "Ten lords-a-leaping", "Seven swans-a-swimming",
            "Four calling birds", "Four colly birds", "Six geese-a-laying", "Eight maids-a-milking", "Nine ladies dancing",
            "Eleven pipers piping", "Twelve drummers drumming",
            "A partridge", "Pear tree", "Turtle doves", "Doves", "French hens", "Calling birds", "Gold rings", "Geese",
            "Swans", "Maids", "Ladies", "Lords", "Pipers", "Drummers", "Dancers"
        ],
        "answer_categories": {
            "santa": ["A partridge in a pear tree", "A partridge", "Pear tree", "Five gold rings", "Five golden rings", "Gold rings"], 
            "christmas-tree": ["Two turtle doves", "Turtle doves", "Doves"],
            "christmas-wreath": ["Three French hens", "French hens"],
            "christmas-candle": ["Four calling birds", "Four colly birds", "Calling birds", "Six geese-a-laying", "Geese", "Eight maids-a-milking", "Maids", "Eleven pipers piping", "Pipers", "Seven swans-a-swimming", "Swans"],
            "christmas-tree-topper": ["Twelve drummers drumming", "Drummers", "Ten lords-a-leaping", "Lords"],
            "one-in-a-rudolph": ["Nine ladies dancing", "Ladies", "Dancers"],
        },
        "points": 10,
    },
    {
        "id": 24, #Could have a lot of answers
        "question": "Name a winter activity",
        "answers": [
            "Sledding", "Building a snowman", "Ice skating", "Skiing", "Snowboarding", "Ice fishing",
            "Snowball fight", "Making snow angels", "Snowshoeing", "Cross-country skiing", "Tobogganing", "Snow tubing",
            "Ice hockey", "Curling", "Snowmobiling", "Dog sledding", "Ice climbing", "Sleigh ride", "Building a snow fort",
            "Winter hiking", "Bonfire", "Christmas caroling", "Skating", "Downhill skiing", "Bobsledding", "Luge",
            "Ski jumping", "Polar plunge", "Winter camping", "Ice sculpting", "Shoveling snow", "Drinking hot chocolate",
        ],
        "answer_categories": {
            "santa": ["Sledding"],
            "christmas-tree": ["Building a snowman"],
            "christmas-wreath": ["Ice skating"],
            "christmas-candle": ["Skiing"],
            "christmas-tree-topper": ["Snowboarding"],
            "one-in-a-rudolph": ["Ice fishing"],
        },
        "points": 10,
    },
    {
        "id": 25, #Complete
        "question": "Name an artist with a Christmas album",
        "answers": [
            "Mariah Carey", "Bing Crosby", "Michael Bublé", "Elvis Presley", "Dolly Parton", "Ariana Grande", "The Chipmunks"
            "Frank Sinatra", "Nat King Cole", "Andy Williams", "Dean Martin", "Johnny Mathis", "Perry Como", "Burl Ives",
            "Brenda Lee", "Justin Bieber", "Kelly Clarkson", "Pentatonix", "Celine Dion", "Josh Groban", "Carrie Underwood",
            "Whitney Houston", "Barbra Streisand", "The Jackson 5", "The Carpenters", "Sia", "John Legend", "Gwen Stefani",
            "Mannheim Steamroller", "Trans-Siberian Orchestra", "Andrea Bocelli", "Garth Brooks", "Willie Nelson", "The Beach Boys"
            "Amy Grant", "Bob Dylan", "Cher", "Barry Manilow", "Neil Diamond", "Idina Menzel", "Kenny Rogers", "Meghan Trainor",
            "Stevie Wonder", "The Ronettes", "NSYNC", "Diana Ross", "The Everly Brothers"
        ],
        "answer_categories": {
            "santa": ["Mariah Carey", "Bing Crosby", "Frank Sinatra"],
            "christmas-tree": ["Nat King Cole", "Dolly Parton", "Ariana Grande"],
            "christmas-wreath": ["The Beach Boys", "Bob Dylan", "Neil Diamond", "Kelly Clarkson"],
            "christmas-candle": ["NSYNC", "The Ronettes", "Justin Bieber"],
            "christmas-tree-topper": ["Michael Bublé", "Elvis Presley", "The Chipmunks", "Andy Williams", "Dean Martin", "Johnny Mathis", "Perry Como", "Burl Ives", "Brenda Lee", "Pentatonix", "Celine Dion", "Josh Groban", "Carrie Underwood", "Whitney Houston", "Barbra Streisand"
                                      "The Carpenters", "Sia", "John Legend", "Gwen Stefani", "Mannheim Steamroller", "Trans-Siberian Orchestra", "Andrea Bocelli", "Garth Brooks", "Willie Nelson", "Amy Grant", "Cher", "Barry Manilow", "Idina Menzel", "Kenny Rogers", "Meghan Trainor", "Stevie Wonder", "Diana Ross", "The Everly Brothers"],
            "one-in-a-rudolph": ["The Jackson 5"],
        },
        "points": 10,
    },
    {
        "id": 26, #Could have a lot of answers, but should be manageable
        "question": "Name a way Santa could get into your house",
        "answers": [
            "Down the chimney", "Through the front door", "Through a window", "Through the fireplace", "With a magic key", "Through a secret passage",
            "Magic", "Reindeer magic", "Teleportation", "Magic dust", "Through the garage", "Through the back door",
            "Through the roof", "Through the attic", "Through a skylight", "Through the keyhole", "Through the pet door",
            "Through the air vents", "Through the walls", "Shrinking down", "With a lockpick", "With a skeleton key",
            "With a garage door opener", "Key under the doormat", "Through the basement window", "Through the mail slot",
            "Through the dryer vent", "Through a trapdoor", "Elves let him in", "Rings the doorbell",
            "Knocks on the door", "Using a ladder",
        ],
        "answer_categories": {
            "santa": ["Down the chimney"],
            "christmas-tree": ["Through the front door"],
            "christmas-wreath": ["Through a window"],
            "christmas-candle": ["Through the fireplace"],
            "christmas-tree-topper": ["With a magic key"],
            "one-in-a-rudolph": ["Through a secret passage"],
        },
        "points": 10,
    },
]