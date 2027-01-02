# One-in-a-Rudolph answers:
# Q1: Cupid
# Q2: Mince pie
# Q3: Scientology
# Q4: Happy Xmas, War is Over
# Q5: Rum cake
# Q6: The Star
# Q7: Saturnalia
# Q8: Heavenly Host
# Q9: Christmas Pickle
# Q10: Mr. Narwhal
# Q11: Axl
# Q12: Extension cord
# Q13: Coquito
# Q14: Rubik's cube
# Q15: Yuletide camellia
# Q16: Cookware
# Q17: North Pole
# Q18: Iceland
# Q19: Nine ladies dancing, Ladies, Dancers
# Q20: The Jackson 5

# Make default sound louder
# Remove the edit game, share game, create a game, and restore saved draft button, but keep the functionality,
# just make the buttons not show up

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
            "christmas-tree-topper": ["Vixen"],
            "one-in-a-rudolph": ["Cupid"],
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
            "Candy canes", "Cheese", "Pie", "Thank-you note", "Wish list", "Boots", "Stockings",
            "Chocolate", "Candy", "Oranges", "Cupcakes", "Muffins", "Pretzels", "Reindeer food", "Magic key", "Drawing",
        ],
        "answer_categories": {
            "santa": ["Cookies", "Milk", "Shoes", "Boots"],
            "christmas-tree": ["Carrots", "Hay", "Oats", "Apples", "Sugar cubes", "Porridge", "Biscuits"],
            "christmas-wreath": ["Hot chocolate", "Cocoa", "Tea", "Coffee", "Water", "Eggnog", "Stockings"],
            "christmas-candle": ["Alcohol", "Brandy", "Sherry", "Whiskey", "Beer", "Wine", "Guinness", "Rum", "Chocolate", "Candy", "Oranges", "Cupcakes", "Muffins", "Pretzels", "Reindeer food", "Magic key", "Drawing"],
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
            "Samaritanism", "Falun Gong", "Tenrikyo", "Paganism", "Jewish",
            "Jehovah's Witnesses", "Iglesia ni Cristo", "United Church of God", "Asatru", "Heathenry", "Agnosticism", "Bon",
        ],
        "answer_categories": {
            "santa": ["Judaism", "Jewish"],
            "christmas-tree": ["Islam", "Paganism", "Atheism"],
            "christmas-wreath": ["Buddhism"],
            "christmas-candle": ["Hinduism", "Jehovah's Witnesses", "Iglesia ni Cristo", "United Church of God", "Asatru", "Heathenry", "Agnosticism", "Bon"],
            "christmas-tree-topper": ["Sikhism", "Jainism", "Zoroastrianism", "Baha'i Faith", "Shinto", "Taoism", "Confucianism", "Rastafari", "Wicca", "Satanism", "Quakerism", "Christadelphians", "Hare Krishna", "Druze", "Yazidism", "Mandaeism", "Samaritanism", "Falun Gong", "Tenrikyo"],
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
            "Underneath the Tree", "Step Into Christmas", "Driving Home for Christmas", "I Saw Mommy Kissing Santa Claus", "Here Comes Santa Claus",
            "Good King Wenceslas", "Ding Dong Merrily on High", "Up on the Housetop", "Christmas Baby Please Come Home", "Merry Christmas Everyone",
            "Do You Hear What I Hear?", "I Want a Hippopotamus for Christmas", "Mele Kalikimaka", "Christmas Time Is Here", "Where Are You Christmas?",
            "The Holly and the Ivy",
        ],
        "answer_categories": {
            "santa": ["Jingle Bells", "Silent Night", "We Wish You a Merry Christmas", "Deck the Halls", "O Holy Night", "All I Want for Christmas Is You",
                      "Rudolph the Red-Nosed Reindeer", "White Christmas", "Jingle Bell Rock", "Last Christmas", "Let It Snow", "Santa Claus Is Comin' to Town"],
            "christmas-tree": ["Feliz Navidad"],
            "christmas-wreath": ["Joy to the World", "Hark! The Herald Angels Sing", "O Come All Ye Faithful", "Away in a Manger", "The First Noel", "O Christmas Tree"],
            "christmas-candle": ["Carol of the Bells", "The Little Drummer Boy", "It's Beginning to Look a Lot Like Christmas", "Have Yourself a Merry Little Christmas",
                                 "Underneath the Tree", "Step Into Christmas", "Driving Home for Christmas", "I Saw Mommy Kissing Santa Claus", "Here Comes Santa Claus",
                                 "Good King Wenceslas", "Ding Dong Merrily on High", "Up on the Housetop", "Christmas Baby Please Come Home", "Merry Christmas Everyone",
                                 "Do You Hear What I Hear?", "I Want a Hippopotamus for Christmas", "Mele Kalikimaka", "Christmas Time Is Here", "Where Are You Christmas?",
                                 "The Holly and the Ivy"],
            "christmas-tree-topper": ["Frosty the Snowman", "The Christmas Song", "Rockin' Around the Christmas Tree", "Winter Wonderland", "Sleigh Ride", "Blue Christmas", "Santa Baby", "Silver Bells", "Do They Know It's Christmas?", "Wonderful Christmastime", "Run Rudolph Run", "I'll Be Home for Christmas", "A Holly Jolly Christmas", "Fairytale of New York", "Mistletoe", "It's the Most Wonderful Time of the Year", "God Rest Ye Merry Gentlemen", "O Come, O Come, Emmanuel", "You're a Mean One, Mr. Grinch", "The Twelve Days of Christmas", "Angels We Have Heard on High", "We Three Kings", "Little Town of Bethlehem", "What Child Is This?", "Santa Tell Me", "Mary, Did You Know", "Grandma got Ran Over By a Reindeer"],
            "one-in-a-rudolph": ["Happy Xmas", "War is Over"],
        },
        "points": 10,
    },
    {
        "id": 5, #Complete
        "question": "Name a Christmas dessert",
        "answers": [
            "Gingerbread", "Pudding", "Fruitcake", "Yule log", "Panettone", "Pie",
            "Peppermint bark", "Fudge", "Cookies", "Cheesecake", "Trifle", "Stollen", "Bûche de Noël",
            "Lebkuchen", "Pfefernusse", "Shortbread", "Snickerdoodles",
            "Rum balls", "Chocolate truffles", "Toffee", "Buckeyes", "Candy canes", "Cinnamon rolls", "Brownies",
            "Red velvet cake", "Pavlova", "Turrón", "Polvorones", "Panforte", "Rum cake", "Plum pudding",
            "Mince pie", "Pumpkin pie", "Pecan pie", "Apple pie", "Sugar cookies", "Christmas cake", "Figgy pudding", "Gingerbread house",
            "Peanut brittle", "Marzipan", "Tiramisu", "King cake", "Chocolate cake", "Buñuelos", "Kringle",
        ],
        "answer_categories": {
            "santa": ["Gingerbread", "Cookies", "Pie"],
            "christmas-tree": ["Pudding", "Brownies", "Plum pudding"],
            "christmas-wreath": ["Fruitcake", "Cheesecake", "Red velvet cake"],
            "christmas-candle": ["Yule log", "Peppermint bark", "Fudge", "Shortbread", "Cinnamon rolls", "Candy canes",
                                 "Mince pie", "Pumpkin pie", "Pecan pie", "Apple pie", "Sugar cookies", "Christmas cake", "Figgy pudding", "Gingerbread house",
                                 "Peanut brittle", "Marzipan", "Tiramisu", "King cake", "Chocolate cake", "Buñuelos", "Kringle"],
            "christmas-tree-topper": ["Panettone", "Trifle", "Stollen", "Bûche de Noël", "Lebkuchen", "Pfefernusse", "Snickerdoodles", "Rum balls", "Chocolate truffles", "Toffee", "Buckeyes", "Pavlova", "Turrón", "Polvorones", "Panforte"],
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
            "Happiest Season", "Violent Night", "The Bishop's Wife", "Four Christmases", "The Star",
            "Spirited", "Noelle", "Red One", "Office Christmas Party", "The Night Before", "Santa Claus The Movie", "A Boy Called Christmas",
            "Prancer", "Jack Frost", "The Man Who Invented Christmas", "Holiday Inn", "Christmas in Connecticut", "The Best Man Holiday",
            "The Preacher's Wife", "Deck the Halls", "Edward Scissorhands",
        ],
        "answer_categories": {
            "santa": ["Elf", "The Grinch", "Grinch", "Charlie Brown Christmas", "Frosty the Snowman", "Rudolph the Red-Nosed Reindeer"],
            "christmas-tree": ["Home Alone", "Home Alone 2", "Die Hard"],
            "christmas-wreath": ["The Polar Express", "It's a Wonderful Life", "Klaus", "Love Actually", "A Christmas Story", "Miracle on 34th Street"],
            "christmas-candle": ["White Christmas", "National Lampoon's Christmas Vacation", "The Santa Clause", "The Nightmare Before Christmas", "The Muppet Christmas Carol", "A Christmas Carol", "Scrooged",
                                 "Spirited", "Noelle", "Red One", "Office Christmas Party", "The Night Before", "Santa Claus The Movie", "A Boy Called Christmas",
                                 "Prancer", "Jack Frost", "The Man Who Invented Christmas", "Holiday Inn", "Christmas in Connecticut", "The Best Man Holiday",
                                 "The Preacher's Wife", "Deck the Halls", "Edward Scissorhands"],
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
            "Crib", "Trough", "Heavenly Host",
            "Shepherd's staff", "Gifts",
        ],
        "answer_categories": {
            "santa": ["Jesus", "Baby Jesus", "Mary", "Joseph"],
            "christmas-tree": ["Manger", "Shepherds", "Wise men", "Three Kings", "Three Wise Men", "Angels"],
            "christmas-wreath": ["Donkey", "Ox", "Camel", "Sheep", "Lambs", "Goats", "Star of Bethlehem", "Star", "Angel"],
            "christmas-candle": ["Gold", "Frankincense", "Myrrh", "Gifts"],
            "christmas-tree-topper": ["Stable", "Hay", "Straw", "Cow", "Cattle", "Magi", "Crib", "Trough", "Shepherd's staff"],
            "one-in-a-rudolph": ["Heavenly Host"],
        },
        "points": 10,
    },
    {
        "id": 9,
        "question": "Name a Christmas tree decoration",
        "answers": [
            "Lights", "Ornaments", "Star", "Tinsel", "Angel",
            "Baubles", "Garland", "Ribbon", "Bows", "Candy canes", "Beads",
            "Paper chains", "Snowflakes", "Icicles", "Pinecones", "Bells", "Glass balls",
            "Gingerbread men", "Tree topper", "Candles", "Lanturns",
            "Flocking", "Fake snow", "Nutcrackers", "Mini presents", "Christmas pickle",
            "Birds", "Glitter", "Dried orange slices", "Snowmen", "Teddy bears",
            "Popcorn strings", "Cranberries", "Berries", "Poinsettias", "Reindeer", "Santa", "Tassels", "Pom poms", "Feathers", "Cinnamon sticks", "Crystals", "Lametta",
        ],
        "answer_categories": {
            "santa": ["Lights", "Ornaments", "Star"],
            "christmas-tree": ["Garland"],
            "christmas-wreath": ["Tinsel", "Angel", "Baubles"],
            "christmas-candle": ["Ribbon", "Bows", "Candy canes", "Beads", "Paper chains", "Snowflakes", "Icicles", "Pinecones", "Bells", "Glass balls", "Gingerbread men", "Tree topper", "Candles", "Lanturns", "Popcorn strings", "Cranberries", "Berries", "Poinsettias", "Reindeer", "Santa", "Tassels", "Pom poms", "Feathers", "Cinnamon sticks", "Crystals", "Lametta"],
            "christmas-tree-topper": ["Flocking", "Fake snow", "Nutcrackers", "Mini presents", "Birds", "Glitter", "Dried orange slices", "Snowmen", "Teddy bears"],
            "one-in-a-rudolph": ["Christmas pickle"],
        },
        "points": 10,
    },
    {
        "id": 10,
        "question": "Name a character from Elf",
        "answers": [
            "Buddy", "Jovie", "Walter Hobbs", "Michael Hobbs", "Emily Hobbs", "Papa Elf", "Ming Ming", "Pom Pom", "Foom Foom", "Leon the Snowman",
            "Santa Claus", "Miles Finch", "Deb", "Eugene", "Mr. Greenway", "Mr. Narwhal", "Arctic Puffin", "Polar Bear", "baby Walrus", "Elf Teacher", "Cobbler Elf",
            "Gimbels Manager", "Gimbels Santa", "Doctor", "Perfume Clerk", "Elves",
            "Morris", "Wanda", "Charlotte Denon", "Carolyn Reynolds", "Mailroom Worker", "Raccoon",
        ],
        "answer_categories": {
            "santa": ["Buddy", "Jovie", "Santa Claus"],
            "christmas-tree": ["Elves"],
            "christmas-wreath": ["Walter Hobbs", "Michael Hobbs", "Emily Hobbs", "Papa Elf"],
            "christmas-candle": ["Ming Ming", "Pom Pom", "Foom Foom", "Leon the Snowman", "Miles Finch", "Deb", "Eugene", "Morris", "Wanda", "Charlotte Denon", "Carolyn Reynolds", "Mailroom Worker", "Raccoon"],
            "christmas-tree-topper": ["Arctic Puffin", "Polar Bear", "baby Walrus", "Elf Teacher", "Cobbler Elf", "Gimbels Manager", "Gimbels Santa", "Doctor", "Perfume Clerk", "Mr. Greenway"],
            "one-in-a-rudolph": ["Mr. Narwhal"],
        },
        "points": 10,
    },
    {
        "id": 11,
        "question": "Name a character from The Grinch (Any version + Don't add Who onto the end of answers)",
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
        "id": 12,
        "question": "Name something you find under a Christmas tree",
        "answers": [
            "Presents", "Tree skirt", "Gift", "Boxes", "Wrapping paper", "Lights", 
            "Packages", "Wrapped gifts", "Bows", "Ribbons", "Toys", "Cat", "Dog", "Cookies", "Nutcracker",
            "Candy canes", "Nativity scene", "Pine needles", "Tree stand", "Water", "Extension cord", "Pets",
            "Christmas village", "Fake snow", "Blanket", "Teddy bears", "Gift tags", "Envelopes", "Gift cards",
            "Letters", "Slippers", "Ornaments", "Santa figurine", "Branches", "Coal",
            "Train set", "Gift bags", "Puppy", "Kitten", "Elf on the Shelf", "Children", "Power strip", "Snowman",
        ],
        "answer_categories": {
            "santa": ["Presents", "Gift", "Boxes", "Packages", "Wrapped gifts"],
            "christmas-tree": ["Tree skirt"],
            "christmas-wreath": ["Wrapping paper", "Bows", "Ribbons", "Toys", "Cat", "Dog", "Pine needles", "Tree stand", "Pets", "Coal"],
            "christmas-candle": [ "Cookies", "Nutcracker", "Candy canes", "Nativity scene", "Lights", "Train set", "Gift bags", "Puppy", "Kitten", "Elf on the Shelf", "Children", "Power strip", "Snowman"],
            "christmas-tree-topper": ["Water",  "Christmas village", "Fake snow", "Blanket", "Teddy bears", "Gift tags", "Envelopes", "Gift cards", "Letters", "Slippers", "Ornaments", "Santa figurine", "Branches"],
            "one-in-a-rudolph": ["Extension cord"],
        },
        "points": 10,
    },
    {
        "id": 13,
        "question": "Name a Christmas drink",
        "answers": [ 
            "Eggnog", "Hot chocolate", "Apple cider", "Mulled wine", "Peppermint mocha", "Wassail", "Hot buttered rum", "Glühwein", "Coquito", "Ponche navideño", "Tom and Jerry", "Poinsettia cocktail", "Snowball", "Cranberry spritzer",
            "Gingerbread latte", "Candy cane martini", "Peppermint hot chocolate", "Eggnog latte", "Spiked eggnog", "Mulled cider", "Spiced cider", "Sparkling cider", "Glögg", "Jouluglögi", "Rompope", "Ponche crema", "Sorrel drink",
            "Christmas punch", "Christmas coffee", "Mexican hot chocolate", "Hot toddy", "Hot cranberry cider", "Spiced hot chocolate", "Rum eggnog", "Hot apple juice", "Sherry", "Champagne",  "Cocoa", "Tea", "Cider", "Whiskey", "Brandy",
            "Irish cream", "Peppermint schnapps", "Amaretto", "Port", "Sangria", "Punch", "Kinderpunsch", "Smoking Bishop", "Atole", "Cola de mono", "Bombardino",
        ],
        "answer_categories": {
            "santa": [ "Eggnog", "Hot chocolate"],
            "christmas-tree": ["Champagne"],
            "christmas-wreath": ["Cocoa", "Tea", "Cider", "Whiskey", "Brandy"],
            "christmas-candle": [ "Apple cider", "Mulled wine", "Peppermint mocha", "Wassail", "Hot buttered rum", "Glühwein", "Ponche navideño", "Tom and Jerry", "Poinsettia cocktail", "Snowball", "Cranberry spritzer",
            "Gingerbread latte", "Candy cane martini", "Irish cream", "Peppermint schnapps", "Amaretto", "Port", "Sangria", "Punch", "Kinderpunsch", "Smoking Bishop", "Atole", "Cola de mono", "Bombardino"],
            "christmas-tree-topper": ["Peppermint hot chocolate", "Eggnog latte", "Spiked eggnog", "Mulled cider", "Spiced cider", "Sparkling cider", "Glögg", "Jouluglögi", "Rompope", "Ponche crema", "Sorrel drink",
            "Christmas punch", "Christmas coffee", "Mexican hot chocolate", "Hot toddy", "Hot cranberry cider", "Spiced hot chocolate", "Rum eggnog", "Hot apple juice", "Sherry"],
            "one-in-a-rudolph": ["Coquito"],
        },
        "points": 10,
    },
    {
        "id": 14,
        "question": "Name a stocking stuffer",
        "answers": [
            "Toothpaste", "Deodorant", "Hand sanitizer", "Pens", "Pencils", "Notebook", "Journal", "Bookmarks", "Erasers", "Markers", "Flashlight", "Gloves", "Mittens", "Scarf", "Hair clips",
            "Hairbrush", "Nail file", "Soap", "Shampoo", "Face masks", "Stuffed animals", "Fidget toys", "Yo-yos", "Rubik's cube", "Small games", "Cookies", "Popcorn", "Beef jerky", "Tea bags",
            "Hot sauce", "Fridge magnets", "Sunglasses", "Shoelaces", "Lottery tickets", "Scratch-Off tickets", "Candy", "Toys", "Coal",
            "Chocolate", "Oranges", "Socks", "Lip balm", "Chapstick", "Gum", "Mints", "Toothbrush", "Lotion", "Gift cards", "Keychain", "Batteries", "Stickers", "Crayons", "Playing cards",
        ],
        "answer_categories": {
            "santa": ["Toothpaste", "Deodorant", "Hand sanitizer", "Pens", "Pencils", "Candy", "Coal"],
            "christmas-tree": ["Notebook", "Journal", "Bookmarks", "Erasers", "Markers"],
            "christmas-wreath": ["Flashlight", "Gloves", "Mittens", "Scarf", "Hair clips", "Stuffed animals", "Fidget toys", "Yo-yos", "Toys"],
            "christmas-candle": ["Hairbrush", "Nail file", "Soap", "Shampoo", "Face masks", "Chocolate", "Oranges", "Socks", "Lip balm", "Chapstick", "Gum", "Mints", "Toothbrush", "Lotion", "Gift cards", "Keychain", "Batteries", "Stickers", "Crayons", "Playing cards"],
            "christmas-tree-topper": ["Small games", "Cookies", "Popcorn", "Beef jerky", "Tea bags", "Hot sauce", "Fridge magnets", "Sunglasses", "Shoelaces", "Lottery tickets", "Scratch-Off tickets"],
            "one-in-a-rudolph": ["Rubik's cube"],
        },
        "points": 10,
    },
    {
        "id": 15,
        "question": "Name a plant associated with Christmas",
        "answers": [
            "Christmas tree", "Poinsettia", "Holly", "Mistletoe", "Ivy", "Amaryllis", "Tree",
            "Pine tree", "Fir tree", "Spruce", "Evergreen", "Cedar", "Rosemary", "Christmas cactus", "Paperwhites",
            "Cyclamen", "Christmas rose", "Cranberry", "Winterberry", "Laurel", "Boxwood", "Eucalyptus",
            "Norfolk Island pine", "Frankincense", "Myrrh", "Cinnamon", "Juniper", "Pine", "Fir", 
            
            "Azalea", "Kalanchoe", "Snowdrops", "Wintergreen", "Yew",
            "Douglas fir", "Balsam fir",
            "Gardenia", "Christmas fern",

            "Yuletide camellia",
            "Pohutukawa", "Hellebore", "Nandina", "Pyracantha", "Cypress", "Jerusalem cherry", "Anthurium", "Orchid", "Blue spruce", "Scotch pine",
        ],
        "answer_categories": {
            "santa": ["Christmas tree", "Poinsettia", "Holly", "Mistletoe", "Tree"],
            "christmas-tree": ["Ivy", "Amaryllis"],
            "christmas-wreath": ["Pine tree", "Fir tree", "Spruce", "Evergreen", "Cedar", "Pine"],
            "christmas-candle": ["Azalea", "Kalanchoe", "Snowdrops", "Wintergreen", "Yew", "Douglas fir", "Balsam fir", "Gardenia", "Christmas fern", "Pohutukawa", "Hellebore", "Nandina", "Pyracantha", "Cypress", "Jerusalem cherry", "Anthurium", "Orchid", "Blue spruce", "Scotch pine"],
            "christmas-tree-topper": ["Rosemary", "Christmas cactus", "Paperwhites", "Cyclamen", "Christmas rose", "Cranberry", "Winterberry", "Laurel", "Boxwood", "Eucalyptus",
            "Norfolk Island pine", "Frankincense", "Myrrh", "Cinnamon", "Juniper", "Fir"],
            "one-in-a-rudolph": ["Yuletide camellia"],
        },
        "points": 10,
    },
    {
        "id": 16,
        "question": "Name a category of gifts you receive at Christmas (Jewelry, for example)",
        "answers": [
            "Toys", "Books", "Clothes", "Electronics", "Perfume", "Tickets", "Technology", "Car",
            "Jewelry", "Watch", "Video games", "Gift cards", "Cash", "Phone", "Tablet", "Laptop", "Headphones",
            "Smartwatch", "Bike", "Sweater", "Socks", "Slippers", "Pajamas", "Candles", "Cologne",
            "Makeup", "Skincare", "Board game", "Puzzle", "LEGO", "Doll", "Action figure", "Stuffed animal",
            "Tools", "Cookware", "Wine", "Chocolate", "Out on a Limb", "Clothing", "Alcohol", "Shoes", "Equipment", "Furniture",
            "Instruments", "Plants", "Subscriptions", "Trips", "Travel", "Memberships", "Cameras", "Stocks", "Bonds",
            "Food", "Games", "Collectibles", "Art", "Home decor", "Accessories", "Bags", "Sports gear", "Beauty", "Kitchen appliances", "Experiences", "Money", "Pets", "Craft supplies", "Stationery", "Blankets",
        ],
        "answer_categories": {
            "santa": ["Toys", "Clothes", "Electronics", "Technology", "Clothing"],
            "christmas-tree": ["Jewelry"],
            "christmas-wreath": ["Perfume", "Tickets", "Watch", "Books", "Video games", "Gift cards", "Cash", "Phone", "Tablet", "Laptop", "Headphones", "Smartwatch", "Shoes", "Chocolate", "Furniture", "Car"],
            "christmas-candle": ["Bike", "Sweater", "Socks", "Slippers", "Pajamas", "Candles", "Cologne", "Makeup", "Skincare", "Board game", "Puzzle", "LEGO", "Doll", "Action figure", "Stuffed animal", "Tools", "Food", "Games", "Collectibles", "Art", "Home decor", "Accessories", "Bags", "Sports gear", "Beauty", "Kitchen appliances", "Experiences", "Money", "Pets", "Craft supplies", "Stationery", "Blankets"],
            "christmas-tree-topper": [ "Wine", "Out on a Limb", "Alcohol", "Equipment", "Instruments", "Plants", "Subscriptions", "Trips", "Travel", "Memberships", "Cameras", "Stocks", "Bonds"],
            "one-in-a-rudolph": ["Cookware"],
        },
        "points": 10,
    },
    {
        "id": 17,
        "question": "Name a Christmas travel destination in the United States (Say the town only)",
        "answers": [
            "New York City", "Chicago", "Boston", "Philadelphia", "Washington, D.C.",
            "Nashville", "Branson", "Williamsburg", "St. Augustine", "Gatlinburg",
            "Pigeon Forge", "Asheville", "Park City", "Vail", "Aspen",
            "Jackson Hole", "Lake Placid", "Portland", "San Francisco", "Los Angeles",
            "San Diego", "New Orleans", "Santa Fe", "Newport", "Charleston",
            "Omaha", "Cleveland", "Dallas", "Orlando", "Key West",
            "Solvang", "Helen", "Durango", "Frankenmuth", "Leavenworth",
            "Bethlehem", "Santa Claus", "North Pole", "McAdenville", "Kennebunkport",
            "Woodstock", "Mackinac Island",
            "Miami",
            "Natchitoches", "Mystic", "Galena", "Stowe", "Cape May", "Hershey", "Nantucket", "Sedona", "Breckenridge", "Telluride", "Fredericksburg", "Lititz", "Grapevine", "Lake Geneva", "Noel",
                ],
        "answer_categories": {
            "santa": ["New York City", "Miami", "Orlando", "Los Angeles", "San Diego", "Key West", "San Francisco"],
            "christmas-tree": ["Chicago", "Boston", "Philadelphia", "Washington, D.C."],
            "christmas-wreath": ["Nashville", "Branson", "Williamsburg", "St. Augustine", "Gatlinburg", "Pigeon Forge", "Asheville", "Park City", "Vail", "Aspen"],
            "christmas-candle": ["Jackson Hole", "Lake Placid", "Portland", "New Orleans", "Santa Fe", "Newport", "Charleston", "Omaha", "Cleveland", "Dallas", "Natchitoches", "Mystic", "Galena", "Stowe", "Cape May", "Hershey", "Nantucket", "Sedona", "Breckenridge", "Telluride", "Fredericksburg", "Lititz", "Grapevine", "Lake Geneva", "Noel"],
            "christmas-tree-topper": ["Solvang", "Helen", "Durango", "Frankenmuth", "Leavenworth", "Bethlehem", "Santa Claus", "McAdenville", "Kennebunkport", "Woodstock", "Mackinac Island"],
            "one-in-a-rudolph": ["North Pole"],
        },
        "points": 10,
    },
    {
        "id": 18,
        "question": "Name a country with unique Christmas tradition/celebration",
        "answers": [
            "Mexico", "Japan", "Sweden", "Philippines", "Iceland", "Norway",
            "Germany", "Austria", "Finland", "Denmark", "Netherlands", "Belgium", "France", "Italy", "Spain", "Portugal",
            "Poland", "Ukraine", "Russia", "Czech Republic", "Hungary", "Greece", "Ireland", "England", "Scotland",
            "Australia", "New Zealand", "South Africa", "Venezuela", "Guatemala", "Brazil", "Colombia", "Puerto Rico",
            "Ethiopia", "Lebanon", "India", "South Korea", "China", "Canada", "United States", "Georgia", "Armenia", "Peru",
            "Nicaragua", "Jamaica", "Trinidad and Tobago", "Guyana"
        ],
        "answer_categories": {
            "santa": ["United States", "Mexico", "Canada"],
            "christmas-tree": ["Japan", "Sweden", "Philippines"],
            "christmas-wreath": ["Norway", "Germany", "Austria", "Finland", "Denmark", "Netherlands", "Belgium", "France", "Italy", "Spain", "Portugal"],
            "christmas-candle": ["Poland", "Ukraine", "Russia", "Czech Republic", "Hungary", "Greece", "Ireland", "England", "Scotland"],
            "christmas-tree-topper": ["Australia", "New Zealand", "South Africa", "Venezuela", "Guatemala", "Brazil", "Colombia", "Puerto Rico",
                        "Ethiopia", "Lebanon", "India", "South Korea", "China", "Georgia", "Armenia", "Peru",
                        "Nicaragua", "Jamaica", "Trinidad and Tobago", "Guyana"],
            "one-in-a-rudolph": ["Iceland"],
        },
        "points": 10,
    },
    {
        "id": 19,
        "question": "Name a gift from The 12 Days of Christmas",
        "answers": [
            "A partridge in a pear tree", "Two turtle doves", "Three French hens", "Five gold rings", "Ten lords-a-leaping", "Seven swans-a-swimming",
            "Four calling birds", "Six geese-a-laying", "Eight maids-a-milking", "Nine ladies dancing",
            "Eleven pipers piping", "Twelve drummers drumming",
            "A partridge", "Pear tree", "Turtle doves", "Doves", "French hens", "Calling birds", "Gold rings", "Geese",
            "Swans", "Maids", "Ladies", "Lords", "Pipers", "Drummers", "Dancers",
            "Colly birds", "Canary birds",
        ],
        "answer_categories": {
            "santa": ["A partridge in a pear tree", "A partridge", "Pear tree", "Five gold rings", "Gold rings"], 
            "christmas-tree": ["Two turtle doves", "Turtle doves", "Doves"],
            "christmas-wreath": ["Three French hens", "French hens"],
            "christmas-candle": ["Four calling birds", "Calling birds", "Six geese-a-laying", "Geese", "Eight maids-a-milking", "Maids", "Eleven pipers piping", "Pipers", "Seven swans-a-swimming", "Swans", "Colly birds", "Canary birds"],
            "christmas-tree-topper": ["Twelve drummers drumming", "Drummers", "Ten lords-a-leaping", "Lords"],
            "one-in-a-rudolph": ["Nine ladies dancing", "Ladies", "Dancers"],
        },
        "points": 10,
    },
    {
        "id": 20,
        "question": "Name an artist with a Christmas album",
        "answers": [
            "Mariah Carey", "Bing Crosby", "Michael Bublé", "Elvis Presley", "Dolly Parton", "Ariana Grande", "The Chipmunks",
            "Frank Sinatra", "Nat King Cole", "Andy Williams", "Dean Martin", "Johnny Mathis", "Perry Como", "Burl Ives",
            "Brenda Lee", "Justin Bieber", "Kelly Clarkson", "Pentatonix", "Celine Dion", "Josh Groban", "Carrie Underwood",
            "Whitney Houston", "Barbra Streisand", "The Jackson 5", "The Carpenters", "Sia", "John Legend", "Gwen Stefani",
            "Mannheim Steamroller", "Trans-Siberian Orchestra", "Andrea Bocelli", "Garth Brooks", "Willie Nelson", "The Beach Boys",
            "Amy Grant", "Bob Dylan", "Cher", "Barry Manilow", "Neil Diamond", "Idina Menzel", "Kenny Rogers", "Meghan Trainor",
            "Stevie Wonder", "The Ronettes", "NSYNC", "Diana Ross", "The Everly Brothers",
            "Taylor Swift", "Kylie Minogue", "She & Him", "Sufjan Stevens", "CeeLo Green", "Ella Fitzgerald", "Luther Vandross", "James Taylor", "Rod Stewart",
            "Reba McEntire", "Blake Shelton", "Tony Bennett", "Gene Autry", "Boyz II Men", "Destiny's Child", "Christina Aguilera", "Jessica Simpson",
            "John Denver", "Kenny G", "George Strait", "The Temptations", "Lindsey Stirling", "Tori Kelly",
        ],
        "answer_categories": {
            "santa": ["Mariah Carey", "Bing Crosby", "Frank Sinatra"],
            "christmas-tree": ["Nat King Cole", "Dolly Parton", "Ariana Grande"],
            "christmas-wreath": ["The Beach Boys", "Bob Dylan", "Neil Diamond", "Kelly Clarkson"],
            "christmas-candle": ["NSYNC", "The Ronettes", "Justin Bieber",
                                 "Taylor Swift", "Kylie Minogue", "She & Him", "Sufjan Stevens", "CeeLo Green", "Ella Fitzgerald", "Luther Vandross", "James Taylor", "Rod Stewart",
                                 "Reba McEntire", "Blake Shelton", "Tony Bennett", "Gene Autry", "Boyz II Men", "Destiny's Child", "Christina Aguilera", "Jessica Simpson",
                                 "John Denver", "Kenny G", "George Strait", "The Temptations", "Lindsey Stirling", "Tori Kelly"],
            "christmas-tree-topper": ["Michael Bublé", "Elvis Presley", "The Chipmunks", "Andy Williams", "Dean Martin", "Johnny Mathis", "Perry Como", "Burl Ives", "Brenda Lee", "Pentatonix", "Celine Dion", "Josh Groban", "Carrie Underwood", "Whitney Houston", "Barbra Streisand",
                                      "The Carpenters", "Sia", "John Legend", "Gwen Stefani", "Mannheim Steamroller", "Trans-Siberian Orchestra", "Andrea Bocelli", "Garth Brooks", "Willie Nelson", "Amy Grant", "Cher", "Barry Manilow", "Idina Menzel", "Kenny Rogers", "Meghan Trainor", "Stevie Wonder", "Diana Ross", "The Everly Brothers"],
            "one-in-a-rudolph": ["The Jackson 5"],
        },
        "points": 10,
    },
]