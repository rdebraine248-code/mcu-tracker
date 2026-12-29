# The places added on 29 December 2026 (sources: Wikipedia's episode and film summaries, the Marvel Database, the episode transcripts, the app's own checked entries).
#   python3 places.py            puts them into index.html (safe to run again: what this script added before comes out first)
# N = a new pin {map, id, n, r, at, e}; A = entries for a pin that's there {map, id, e}; W = a world that gets its own map (its old entries move onto it).
import json, re, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../../../index.html')
T, X, S, U, V, F = 'X-Men: The Animated Series', "X-Men '97", 'The Spectacular Spider-Man', 'Spider-Man Unlimited', 'Spider-Noir', 'Your Friendly Neighborhood Spider-Man'
P94 = 'Spider-Man (1994)'
N = [
 # Earth-92131, the animated X-Men and the 1994 Spider-Man
 ('animx', 'ax-paris', 'Paris', 'France', [48.86, 2.35], [
   [T+'#10', 'World Peace Conference', "Apocalypse breaks up the World Peace Conference and sets his four Horsemen loose on the world."],
   [T+'#73', '1944', "Captain Sawyer sends Logan to free the scientist Andre Cocteau from an enemy castle in the mountains, with Captain America as his backup."]]),
 ('animx', 'ax-cassidy', 'Cassidy Keep', 'Ireland', [53.9, -9.3], [
   [T+'#31', '', "Juggernaut and Black Tom hold Lilandra in the Cassidy family's castle, and Banshee and the X-Men fight to free her until Gladiator carries her off."]]),
 ('animx', 'ax-mississippi', "Rogue's hometown", 'Caldecott County, Mississippi', [32.35, -90.88], [
   [T+'#22', '', "Rogue remembers her first kiss, which drained her boyfriend Cody, and her father turning her out for being a mutant."]]),
 ('animx', 'ax-arctic', 'The Canadian Arctic', 'Canada', [67.5, -66], [
   [T+'#6', '', "An Inuit camp takes Wolverine in, until Sabretooth burns it down and ties the villagers to an ice bridge rigged to explode."],
   [X+'#15', 'Weapon X', "Wolverine takes his old team to a Weapon X lab overrun by the Brood, and he gets his adamantium back before it explodes."]]),
 ('animx', 'ax-africa', "MjNari's village", 'Near Mount Kilimanjaro, Tanzania', [-3.07, 37.35], [
   [T+'#16', '', "The Shadow King takes over Storm's godson MjNari and then Storm herself, until MjNari lures him back into the astral plane."]]),
 ('animx', 'ax-alberta', 'Alberta', 'Canada', [53.6, -116.2], [
   [T+'#18', '', "Alpha Flight captures Wolverine for the Canadian government, then turns on its orders and helps him escape."],
   [T+'#61', 'Weapon X', "Wolverine goes back to the ruins of the Weapon X lab and learns that many of his memories were faked there."]]),
 ('animx', 'ax-hawaii', 'Off Hilo', 'Hawaii', [19.9, -154.4], [
   [T+'#47', '', "Wolverine and Storm go down with the thawed Omega Red to raise a Soviet nuclear submarine that's about to break up."]]),
 ('animx', 'ax-texas', 'Texas', 'United States', [32.3, -98.6], [
   [X+'#3', 'Dallas', "Forge finds Storm at a bar in Dallas and tells her he can give her back her powers."],
   [X+'#4', "Forge's ranch", "Storm learns that the weapon that took her powers away was based on Forge's designs."],
   [X+'#6', "Forge's ranch", "Storm goes into a cave for a cactus that can save Forge's life, beats the demon Adversary there and gets her powers back."]]),
 ('animx', 'ax-rio', 'Rio de Janeiro', 'Brazil', [-22.95, -43.2], [
   [X+'#7', '', "Roberto da Costa tells his mother that he's a mutant, and she asks him to keep it secret."],
   [X+'#12', '', "X-Force hunts down War, one of Apocalypse's Horsemen, and Archangel executes him on Cable's orders."]]),
 ('animx', 'ax-madripoor', 'Madripoor', 'Southeast Asia', [1.6, 104.6], [
   [X+'#7', '', "The X-Men find Bolivar Trask here, and when Rogue lets him fall to his death, he comes back as a human Sentinel until Cable stops him."]]),
 ('animx', 'ax-galapagos', "Bastion's headquarters", 'The Galápagos Islands', [-0.7, -90.6], [
   [X+'#9', '', "Storm and Jean lead a team into Bastion's base, and Mister Sinister turns Cable against them."]]),
 ('animx', 'ax-harmony', 'Harmony', 'Pennsylvania', [40.8, -80.13], [
   [X+'#8', '', "In Bastion's hometown, Cyclops, Jean and Cable learn that he's part human and part Sentinel, and the townspeople turn into Sentinels and attack them."]]),
 ('animx', 'ax-sahara', 'The Sahara Desert', 'North Africa', [22.5, 12], [
   [X+'#1', '', "The X-Men find Bolivar Trask at a junkyard in the desert, wreck his old Sentinels and a Master Mold, and bring him in."]]),
 ('animx', 'ax-athens', 'Athens', 'Greece', [37.98, 23.73], [
   [X+'#16', '', "Apocalypse brings Gambit back from the dead to be one of his Horsemen."],
   [X+'#17', '', "X-Force finds Apocalypse's corpse with one of Gambit's playing cards beside it."]]),
 ('animx', 'ax-switzerland', 'Gstaad', 'Switzerland', [46.47, 7.29], [
   [X+'#12', '', "A tip from Emma Frost leads X-Force to a lab that Apocalypse has already emptied, where X-Factor is waiting to arrest them."]]),
 ('animx-o', 'ax-moon', 'The Moon', 'The Blue Area', [791, 256], [
   [T+'#43', '', "The X-Men fight the Shi'ar Imperial Guard for Jean's life, and the Phoenix leaves her."]]),
 ('animx-o', 'ax-mojoworld', 'Mojoworld', 'Another dimension', [840, 830], [
   [T+'#24', '', "Mojo snatches the X-Men to fight for their lives on his television shows, until Longshot has them sent home."],
   [X+'#4', '', "On Jubilee's birthday, Mojo traps her and Roberto da Costa in a deadly video game."]]),
 ('animx-o', 'ax-chandilar', 'Chandilar', "The Shi'ar homeworld", [130, 200], [
   [X+'#6', '', "Lilandra announces that she's marrying Charles Xavier, and her sister Deathbird challenges him to give up his memories of Earth."]]),
 # Fox's X-Men
 ('fox', 'lagos', 'Lagos', 'Nigeria', [6.45, 3.39], [
   ['X-Men Origins: Wolverine', '', "Stryker's team storms a compound for the metal he's after, and Logan walks out when they turn on the village it came from."]]),
 ('fox', 'springfield', 'Springfield', 'Ohio', [39.92, -83.81], [
   ['X-Men Origins: Wolverine', '', "Victor finds his old teammate Chris Bradley working at a carnival and kills him."]]),
 ('fox', 'vietnam', 'Vietnam', 'Southeast Asia', [13.5, 108], [
   ['X-Men Origins: Wolverine', '', "Logan and Victor live through a firing squad, and Stryker offers them a place on his team."]]),
 ('fox', 'geneva', 'Geneva', 'Switzerland', [46.2, 6.15], [
   ['X-Men: First Class', '1962', "Erik tears a filling out of a banker's mouth to make him say where Klaus Schmidt is."]]),
 ('fox', 'miami', 'Miami', 'Florida', [25.76, -80.1], [
   ['X-Men: First Class', '1962', "Erik attacks Sebastian Shaw's yacht and nearly drowns holding on to his submarine, until Charles pulls him out."]]),
 ('foxtrn', 'hongkong', 'Hong Kong', 'China', [22.3, 114.17], [
   ['Deadpool 2', '', "Wade cuts down a crime boss and his men, one job of many in his two years as the mercenary Deadpool."]]),
 # The first Spider-Man
 ('raimi', 'centralpark', 'Central Park', 'Manhattan', [40.7812, -73.9665], [
   ['Spider-Man 3', '', "While Peter and Mary Jane watch the stars, a meteorite lands nearby, and the symbiote inside it rides home on his moped."]]),
 ('raimi', 'oscorp', 'OsCorp', 'Long Island', [40.742, -73.71], [
   ['Spider-Man (2002)', '', "Norman Osborn tests his own serum on himself, goes mad and kills his fellow scientist, Dr. Stromm."]]),
 # The Amazing Spider-Man
 ('amazing', 'rooseveltstation', 'The Roosevelt station', 'Under the city', [40.752, -73.978], [
   ['The Amazing Spider-Man 2', '', "In a lab hidden inside an old subway car, Peter finds the video his father left and learns why his parents had to run."]]),
 # Venom's, Blade's and the first Fantastic Four's Earths
 ('blade', 'moscow', 'Moscow', 'Russia', [55.75, 37.62], [
   ['Blade', '', "With Deacon Frost dead, Blade takes his hunt to Moscow."]]),
 # Blade: The Series, outside Detroit
 ('blade', 'berlin', 'Berlin', 'Germany', [52.52, 13.405], [
   ['Blade: The Series#6', "A vampire safe house", "Blade takes Vanessa Sims away from Chase's guards and blows the place up with Chase still inside."]]),
 ('blade', 'louisiana', 'Louisiana', 'United States', [31.0, -92.0], [
   ['Blade: The Series#6', "Silvan", "Chase and Krista break up Boone's meeting with vampires from the House of Armaya, and he gets away."]]),
 ('blade', 'paris', 'Paris', 'France', [48.8566, 2.3522], [
   ['Blade: The Series#7', "", "A doctor Blade trusts finds that Vanessa Sims isn't carrying a baby, and Krista kills the vampires sent there with her."]]),
 ('blade', 'vegas', 'Las Vegas', 'Nevada', [36.1699, -115.1398], [
   ['Blade: The Series#9', "", "Sent to close a deal for Marcus, Chase runs into Alex, a pureblood who still loves her and wants to buy her freedom."]]),
 ('blade', 'toronto', 'Toronto', 'Canada', [43.6532, -79.3832], [
   ['Blade: The Series#13', "The conclave", "Blade kills the purebloods of the House of Chthon with Marcus's own virus, then fights Marcus, who escapes with Krista."]]),
 # Runaways: the church's compound (only 'the desert' on screen; Palm Desert on the wiki)
 ('pruned', 'crater', 'The Crater', 'The California desert', [33.72, -116.37], [
   ['Runaways S1–S2#22', '', "Frank locks Leslie and Karolina away, until Karolina's light turns the church against him."]]),
 ('ff', 'blackforest', 'The Black Forest', 'Germany', [48.3, 8.2], [
   ['Fantastic Four: Rise of the Silver Surfer', '', "Sue talks to the Silver Surfer, then Reed's device splits him from his board and the army takes him prisoner."]]),
 ('ff', 'giza', 'Giza', 'Egypt', [29.98, 31.13], [
   ['Fantastic Four: Rise of the Silver Surfer', '', "Snow falls on the pyramids as the Silver Surfer's passing upsets the weather."]]),
 ('ff', 'colorado', "Von Doom's medical center", 'Colorado', [39.3, -106.4], [
   ['Fantastic Four (2005)', '', "Recovering from the cosmic storm in a mountain clinic, the Four find out that it has changed them."]]),
 # The MCU's own Earth
 ('earth', 'yucca', "Damage Control's prison", 'Yucca Valley, California', [34.11, -116.43], [
   ['She-Hulk: Attorney at Law#2', '', "Jen visits Emil Blonsky in his cell and takes his case for parole."],
   ['Ms. Marvel#4', '', "Najma and the other Clandestines break out, and she leaves her son Kamran behind."],
   ['Wonder Man#8', '', "Simon breaks Trevor out, and the two of them fly away."]]),
 ('earth', 'pasadena', 'Pasadena', 'California', [34.15, -118.14], [
   ['Agent Carter#10', 'Isodyne Energy', "Peggy and Jason Wilkes go into Isodyne after the Zero Matter, and it breaks loose and swallows him."],
   ['Agents of S.H.I.E.L.D.#68', 'Momentum Labs', "A ghost freed at Momentum Labs sets the lab to blow and traps Mack, until Ghost Rider burns the ghost."],
   ['Loki S2#5', '1994', "Loki finds Ouroboros living as a science fiction writer who can't sell his books, and asks him to build a TemPad."]]),
 ('earth', 'milwaukee', 'Milwaukee', 'Wisconsin', [43.04, -87.91], [
   ['Agents of S.H.I.E.L.D.#40', '', "Cal shows Skye his old office and realizes she means to leave him behind, just as HYDRA's soldiers burst in."]]),
 ('earth', 'albany', 'Albany', 'New York', [42.65, -73.75], [
   ['Black Widow', '2016', "Ross's men surround a train station, but all they find of Natasha is her tracker and her suit."]]),
]
A = [
 ('animx', 'ax-egypt', [
   [T+'#65', 'Ancient Egypt', "Cable takes the X-Men back to when Apocalypse's pyramid has just been built, to get rid of the Lazarus Chamber that keeps him alive."],
   [T+'#50', 'Cairo, 20 years ago', "Xavier beats the Shadow King on the astral plane, saving young Storm and the city's other children from him."]]),
 ('animx', 'ax-school', [
   [T+'#76', '', "With Magneto's power behind his mind, the dying Xavier calls Lilandra, says goodbye to his X-Men and leaves Earth with her to be healed."],
   [X+'#3', '', "Mister Sinister turns Jean's clone into the Goblin Queen, who traps the X-Men in visions of their worst fears."],
   [X+'#8', '', "Bastion's Prime Sentinels attack the school."]]),
 ('animx', 'ax-ny', [
   [T+'#5', 'The Morlock tunnels', "Storm beats Callisto in a duel for Cyclops and becomes the Morlocks' leader."],
   [T+'#62', 'The Morlock tunnels', "At Christmas, Wolverine's blood saves the young Morlock Leech, and Storm hands the Morlocks back to Callisto."],
   [X+'#2', 'United Nations', "Magneto stands trial, and when X-Cutioner attacks, Storm takes the blast meant for him and loses her powers."],
   [P94+'#9', '', "Spider-Man tears off the alien symbiote with the ringing of a church bell, and it finds Eddie Brock."],
   [P94+'#38', 'The Daily Bugle', "Venom comes for J. Jonah Jameson, and Iron Man drives him off."],
   [P94+'#41', 'George Washington Bridge', "The Green Goblin, who knows who Spider-Man is, kidnaps Mary Jane, and both of them vanish through a portal."]]),
 ('foxtrn', 'ny', [
   ['Deadpool', "Sister Margaret's", "At a bar for mercenaries, Wade meets Vanessa."]]),
 ('raimi', 'manhattan', [
   ['Spider-Man 2', 'A bank', "Doctor Octopus robs a bank and grabs Aunt May, and Spider-Man saves her."],
   ['Spider-Man 3', 'The subway', "In his black suit, Spider-Man fights the Sandman underground and washes him away with a burst water pipe."]]),
 ('amazing', 'manhattan', [
   ['The Amazing Spider-Man', 'The sewers', "Looking for the Lizard, Spider-Man finds the lab Dr. Connors has set up underground."]]),
 ('miles', 'brooklyn', [
   ['Spider-Man: Into the Spider-Verse', "Uncle Aaron's apartment", "Hiding in the apartment, Miles finds out that his uncle Aaron is the Prowler."],
   ['Spider-Man: Across the Spider-Verse', "", "Miles chases the Spot, a man covered in holes, who blames him for what he's become."]]),
 ('miles', 'collider', [
   ['Spider-Man: Into the Spider-Verse', 'Fisk Tower', "Kingpin holds a dinner in Peter Parker's memory above the collider, and the Spider-People slip in among the waiters."]]),
 ('multi', 'EARTH-65B', [
   ['Spider-Man: Across the Spider-Verse', 'Guggenheim Museum', "Gwen fights a Vulture from a Renaissance world, and Miguel O'Hara and Jessica Drew arrive to help her catch him."]]),
 ('multi', 'EARTH-828', [
   ['The Fantastic Four: First Steps', 'Times Square', "Johnny keeps the Silver Surfer from destroying the last bridge by playing her voices from the worlds she helped destroy."],
   ['The Fantastic Four: First Steps', 'Subterranea', "Harvey Elder shelters New Yorkers in his underground city while Galactus comes for Franklin."],
   ['The Fantastic Four: First Steps', 'New York', "Sue pushes Galactus toward the portal with all her strength, and Shalla-Bal drives him through it."]]),
 ('ff', 'ny', [
   ['Fantastic Four (2005)', 'Baxter Building', "Victor powers Reed's machine and turns Ben human again, and his own powers grow as he does it."],
   ['Fantastic Four (2005)', 'Manhattan', "Johnny and Sue trap Doom in fire, and Reed and Ben douse him with cold water until he freezes solid."]]),
 ('blade', 'detroit', [
   ['Blade: The Series#1', "The Detroit River", "The body of Krista's twin brother Zack is found by the river, and the police put it down to gang violence."],
   ['Blade: The Series#2', "The Van Sciver House Gallery", "Krista gets into Marcus's party under a false name, then gets him in her rifle's sights, and he admits that he killed her brother."],
   ['Blade: The Series#3', "Cain's ash lab, West Mile", "Chase's team raids a warehouse full of vampire ash, and Krista kills Fritz before Blade can take him alive."],
   ['Blade: The Series#4', "The hidden lab", "Sands leads Blade back to the place where vampires were kept in cages and cut open, and a scalpel left there points to a doctor."],
   ['Blade: The Series#5', "The Bad Bloods' hideout", "Steppin' Razor holds Blade here to trade him to Marcus, until Shen finds the place and gets his serum into him."],
   ['Blade: The Series#8', "Blade's childhood home", "Steppin' Razor uses Robert Brooks as bait, and Blade fights him until Robert kills him with Blade's sword."],
   ['Blade: The Series#10', "Marcus and Isabel's store", "A century ago, Marcus refuses to pay Damek for protection, and Damek kills his wife Isabel."],
   ['Blade: The Series#11', "Thrash", "Bethany goes to this metal club as bait for the man who took her sister, and she is taken too."],
   ['Blade: The Series#13', "Blade's hideout", "Marcus brings Krista to what is left of Blade's base and asks how long she has been working for Blade."]]),
 ('pruned', 'la', [
   ['Runaways S1–S2#10', "PRIDE's dig site", "The teens fight their parents and lose Karolina to Jonah, then rescue her and go on the run, framed for murder."]]),
 ('pruned', 'neworleans', [
   ['Cloak & Dagger#1', "Roxxon's oil rig", "The night a Roxxon rig explodes off the coast, Tandy loses her father, Tyrone loses his brother and both are given their powers."],
   ['Cloak & Dagger#10', 'Roxxon', "Tyrone and Tandy save the city from the energy Roxxon has been drilling for."]]),
 ('earth', 'mojave', [
   ['Iron Man 2', 'Edwards Air Force Base', "Rhodey lands at the base in one of Tony's suits, and Justin Hammer fits it with his weapons."]]),
 ('multi', 'u-751263', [
   [U+'#2', '', "John Jameson has lived through his crash and leads the rebels, and Spider-Man joins them against the High Evolutionary."],
   [U+'#7', '', "This world's Vulture, a hero, helps Spider-Man free the people Sir Ram has been taking off the streets for his experiments."],
   [U+'#13', '', "The Synoptic lets loose millions of symbiotes on the planet."]]),
]
W = {
 'u-noir': ('noir', {'n': 'Earth-62533', 'map': 'ny', 'places': [
   ('office', "Ben's office", "Hell's Kitchen", [40.7615, -73.9895], [
     ['*0'], [V+'#4', '', "Robbie and Janet get Lonnie Lincoln to open up about what the Germans did to him in the war."],
     [V+'#8', '', "Ben and Janet do up the office, which is now called Reilly and Ruiz Investigations."]]),
   ('alcove', 'The Alcove', 'Upper West Side', [40.784, -73.98], [
     [V+'#1', '', "Ben comes to blackmail the singer Cat Hardy, and her bodyguard Flint Marko turns to sand and goes after him."],
     [V+'#8', '', "Cat kills Silvermane, the Spider beats Dirk Leyden, and the last dose of the cure goes to Marko."]]),
   ('depot', 'The Standard Oil depot', 'DUMBO, Brooklyn', [40.7045, -73.988], [
     [V+'#1', '', "Cornered here, the arsonist Jimmy Addison bursts into flames, and the private investigator Donegal shoots him dead."]]),
   ('docksroad', 'The road to the docks', 'New York City, exact place unknown', [40.7135, -73.9765], [
     [V+'#2', '', "The Spider comes back after years away, stops Silvermane on his way to a liquor drop, beats his men and warns him off Ben and Janet."]]),
   ('hooverville', 'The Hooverville', 'Central Park', [40.7812, -73.9665], [
     [V+'#3', '', "The mayor's police raid the camp, and Flint Marko and Lonnie Lincoln use their powers to fight them off."]]),
   ('pennstation', 'Penn Station', 'Manhattan', [40.7506, -73.9935], [
     [V+'#3', '', "Ben catches Cat trying to leave town, and Winston captures them both."]]),
   ('diamonds', 'The Diamond District', 'Manhattan', [40.7569, -73.9795], [
     [V+'#4', '', "Dirk Leyden attacks with electricity, and the Spider beats him by cutting off the neighborhood's power."]]),
   ('faberlab', "Dr. Faber's lab", 'New York City, exact place unknown', [40.735, -73.94], [['*1']]),
   ('noirbugle', 'The Daily Bugle', 'Murray Hill', [40.7495, -73.978], [
     [V+'#5', '', "Robbie gets his job back with his story on the Spider's fight with Leyden."]]),
   ('noirfrance', 'France', 'Across the Atlantic', [0, 0], 'noir-fr')]}),
 'u-26496': ('spectacular', {'n': 'Earth-26496', 'map': 'ny', 'places': [
   ('midtownhigh', 'Midtown High', 'Manhattan', [40.7549, -73.984], [
     ['*0'], [S+'#7', '', "Peter takes Mary Jane to the Fall Formal and has to leave her there to face the Green Goblin."]]),
   ('esu', "Dr. Connors's lab", 'Empire State University', [40.8075, -73.9626], [
     [S+'#2', '', "An accident at the lab turns Max Dillon into Electro."],
     [S+'#3', '', "Dr. Connors turns into the Lizard, and his family is in danger."],
     [S+'#10', '', "The Black Cat tries to steal the black alien ooze brought back from space, and it gets onto Spider-Man."]]),
   ('specoscorp', 'Oscorp', 'Manhattan', [40.7527, -73.9772], [
     [S+'#1', "The Osborns' home", "Adrian Toomes comes for Norman Osborn, who stole his invention, and Spider-Man has to stop the Vulture."],
     [S+'#8', '', "The Green Goblin causes an accident in Otto Octavius's lab, and he comes out of it as Doctor Octopus."]]),
   ('specbugle', 'The Daily Bugle', 'Manhattan', [40.7411, -73.9897], [
     [S+'#6', '', "The Rhino storms the newsroom to make Jameson tell him where Peter Parker is."],
     [S+'#19', '', "Venom crashes in and tells everyone that Peter Parker is Spider-Man."]]),
   ('speccondemned', 'A condemned theater', 'Manhattan', [40.7575, -73.988], [
     [S+'#4', '', "The Shocker lures Spider-Man into an empty theater, and it falls apart around their fight."]]),
   ('specconey', 'Coney Island', 'Brooklyn', [40.5749, -73.9859], [
     [S+'#8', '', "On top of a roller coaster, Doctor Octopus makes Spider-Man choose between the battery he's stolen and Liz Allan."]]),
   ('specrykers', "Ryker's Island", 'East River', [40.7932, -73.886], [
     [S+'#11', '', "Electro helps Doctor Octopus break out with four other villains, and together they become the Sinister Six."],
     [S+'#25', 'The Vault', "Spider-Man is testing a new prison when the Green Goblin lets every inmate out, and the Black Cat and her father help him."]]),
   ('specreserve', 'The Federal Reserve', 'Lower Manhattan', [40.7085, -74.0087], [
     [S+'#22', '', "On a school ride in a police car, Peter and Sally Avril end up in the middle of a fight with the Enforcers."]]),
   ('specopera', 'Manhattan Opera House', 'Manhattan', [40.7726, -73.9835], [
     [S+'#23', '', "Tombstone, Doctor Octopus and Silvermane meet for peace talks on Valentine's Day, until Hammerhead sets them against each other."]])]}),
 'u-yfnsm': ('yfnsm', {'n': 'Earth-86445', 'map': 'ny', 'places': [
   ('yfmidtown', 'Midtown High', 'New York City', [40.7435, -73.915], [
     [F+'#1', '', "On Peter's first day, Doctor Strange and an alien monster burst out of a portal, and a spider that came through with them bites Peter."]]),
   ('yfoscorp', 'Oscorp', 'Manhattan', [40.7527, -73.9772], [
     ['*0'], [F+'#6', '', "Daredevil breaks in to find out what Norman Osborn is hiding, and knocks Peter out."],
     [F+'#10', '', "The interns' projects open a gateway into space, and Doctor Strange and the monster fall back in time to Peter's first day of school."]]),
   ('yf110', "The 110th's hideout", '110th Street, Manhattan', [40.7985, -73.9525], [
     [F+'#3', '', "Lonnie Lincoln joins the 110th Street gang so that its leader will let his little brother go."],
     [F+'#7', '', "The Scorpion attacks the hideout, and Spider-Man gets Lonnie and Pearl out but is badly hurt."]]),
   ('yfhome', "Aunt May's apartment", 'New York City', [40.728, -73.86], [
     [F+'#1', '', "Peter comes home to find Norman Osborn there, waiting to meet him."]]),
   ('yfprison', 'A prison', 'Location unknown', [40.79, -73.886], [
     [F+'#10', '', "May visits Peter's father, Richard Parker, who is alive and behind bars."]])]}),
}
FR = {'noir-fr': {'n': 'France', 'map': 'earth', 'up': 'noir', 'inset': 'France', 'places': [
   ('argonne', 'The Argonne', 'France', [49.25, 4.95], [[V+'#5', '1918', "Freeing prisoners from a German lab in the last days of the war, Ben is bitten by a man who's half spider."]])]}}

J = lambda o: json.dumps(o, ensure_ascii=False, separators=(',', ':'))
def pin(i, n, r, at, e):
    return {'id': i, 'n': n, 'r': r, 'at': at, 'uni': e, 'e': []} if isinstance(e, str) else {'id': i, 'n': n, 'r': r, 'at': at, 'e': e}
L = open(R, encoding='utf8').read().split('\n')
a0 = next(k for k, l in enumerate(L) if l.startswith('const ATLAS = {')); u0 = next(k for k, l in enumerate(L) if l.startswith('const ATLAS_UNI = {'))
import subprocess
B = subprocess.run(['git', 'show', '33c1f7b:index.html'], capture_output=True, text=True, cwd=os.path.dirname(R), encoding='utf8').stdout.split('\n')   # always from the maps as they were
b0, b1 = (next(k for k, l in enumerate(B) if l.startswith(h)) for h in ('const ATLAS = {', 'const ATLAS_UNI = {')); b2 = next(k for k in range(b1, len(B)) if B[k] == '};')
u1 = next(k for k in range(u0, len(L)) if L[k] == '};'); OLD = {'atlas': B[b0:b1], 'uni': B[b1:b2 + 1]}
At, Un = list(OLD['atlas']), list(OLD['uni'])
def block(B, head):   # the lines of one map: from its header to the line that closes it
    s = next(k for k, l in enumerate(B) if l.startswith(head)); e = next(k for k in range(s + 1, len(B)) if B[k].startswith(']')); return s, e
def where(m): return (At, m + ': [') if m in ('earth', 'multi', 'cosmos', 'beyond') else (Un, '"' + m + '": {')
def rows(m): B, h = where(m); s, e = block(B, h); return B, s, e
def load(l): return json.loads(l.rstrip().rstrip(','))
added = new = 0
for m, i, e in A:
    B, s, z = rows(m); hit = [k for k in range(s + 1, z) if B[k].startswith('{') and (load(B[k])['id'] == i or load(B[k])['n'].upper() == i)]
    assert len(hit) == 1, (m, i, hit); p = load(B[hit[0]]); p['e'] += e; added += len(e); B[hit[0]] = J(p) + (',' if B[hit[0]].rstrip().endswith(',') else '')
# VisionQuest's London scenes had been put on the 2005 Fantastic Four films' London; they belong on the main Earth's (found 29 December 2026)
REWORD = {'VisionQuest#7': ('', "In 1939 Phineas Horton sells his estate outside London to build J.I.M., and now Paladin brings Vision there and the Client's men blow up his van."),
          'VisionQuest#8': ('', "At the Horton estate, Ultron kills Virgil Horton and sends nanobots at London, until Vision talks him down and Tommy and Billy revive Vision."),
          'VisionQuest#3': ('', "Hiding at a motel, Tommy reboots the dying Vision in its pool, while the Butcherbird Killer corners Paladin in a victim's penthouse.")}
def line(m, i): B, s, z = rows(m); return B, next(k for k in range(s + 1, z) if B[k].startswith('{') and load(B[k])['id'] == i)
B, k = line('ff', 'london'); ff = load(B[k]); mv = [x for x in ff['e'] if x[0].startswith('VisionQuest')]; ff['e'] = [x for x in ff['e'] if x not in mv]; B[k] = J(ff) + (',' if B[k].rstrip().endswith(',') else '')
B, k = line('earth', 'london'); ld = load(B[k]); ld['e'] = [x for x in ld['e'] if not x[0].startswith('VisionQuest')] + [[x[0], *REWORD.get(x[0], x[1:3])] for x in mv]; B[k] = J(ld) + (',' if B[k].rstrip().endswith(',') else ''); assert len(mv) == 7
for w, (k, m) in W.items():
    B, s, z = rows('multi'); h = next(q for q in range(s + 1, z) if B[q].startswith('{') and load(B[q])['id'] == w); p = load(B[h]); old = p['e']; assert old
    used = set(); pl = []
    for i, n, r, at, e in m['places']:
        if not isinstance(e, str):
            e = [old[int(x[0][1:])] if x[0].startswith('*') else x for x in e]
        pl.append(pin(i, n, r, at, e)); new += 1
    assert all(any(o in q['e'] for q in pl) for o in old), (w, 'an old entry was left behind')
    p2 = {'id': p['id'], 'n': p['n'], 'r': p['r'], 'at': p['at'], 'uni': k, 'e': []}; B[h] = J(p2) + (',' if B[h].rstrip().endswith(',') else '')
    FR[k] = {**{q: v for q, v in m.items() if q != 'places'}, 'places': pl}
for m, i, n, r, at, e in N:
    B, s, z = rows(m); ids = {load(B[k])['id'] for k in range(s + 1, z) if B[k].startswith('{')}; assert i not in ids, (m, i)
    last = max(k for k in range(s + 1, z) if B[k].startswith('{')); B[last] = B[last].rstrip().rstrip(',') + ','; B.insert(last + 1, J(pin(i, n, r, at, e))); new += 1; added += len(e)
for k in list(FR):
    m = FR[k]; pl = [q if isinstance(q, dict) else pin(*q) for q in m['places']]
    hd = ', '.join('"%s": %s' % (q, json.dumps(v)) for q, v in m.items() if q != 'places')
    Un[-2] = Un[-2].rstrip().rstrip(',') + ','; Un[-1:-1] = ['"%s": {%s, "places": [' % (k, hd)] + [J(q) + (',' if n < len(pl) - 1 else '') for n, q in enumerate(pl)] + [']}']
    new += k == 'noir-fr'; added += sum(len(q['e']) for q in pl)
L[a0:u1 + 1] = At + Un
# wording: no dashes, no banned words, a sentence each
for m, i, *q in N: chk = q[-1]
for t in [x for z in (N, A) for q in z for x in q[-1]] + [x for w in W.values() for p in w[1]['places'] if not isinstance(p[4], str) for x in p[4] if len(x) > 1]:
    s = t[2]; assert not re.search(r'[–—]|\b(season|episode|finale|credits|flashback|film|show)\b', s) and s.endswith('.') and len(s) <= 190, (len(s), s)
open(R, 'w', encoding='utf8').write('\n'.join(L)); print('pins', new, 'entries', added)
