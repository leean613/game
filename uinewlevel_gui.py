import lines as ui
import qu_net
import qu_item
import qu_player
import uiToolTip
import localeInfo

import mouseModule
import qu_chat
import uiCommon
import grp
import qu_app

#TODO: Zrobiæ Info box

#0 -> 1
GLORY_1 = [[47778, 1],  [34559, 1], [24505, 20], [24506, 20], [24504, 20], [24499, 50], [24433, 200], [37955, 2000], [51503, 500], [51511, 300], [48562, 1500], [37820, 75], [37815, 100], [86550, 1], [86551, 1], [37856, 5], [37857, 5], [50641, 25]]
#1 -> 2
GLORY_2 = [[47768, 1],  [34509, 1], [35602, 30], [37820, 75], [37815, 100], [37810, 100], [37814, 100], [37813, 100], [37817, 400], [27994, 1000], [20513, 1], [37450, 1500], [37451, 1000], [86550, 2], [86552, 1], [37852, 5], [37853, 5], [37854, 5]]
#2 -> 3
GLORY_3 = [[47769, 1],  [34549, 1], [37820, 75], [37815, 100], [39250, 200], [39251, 200], [39252, 200], [39253, 200], [37845, 5], [37829, 400], [20523, 1], [24505, 25], [24506, 25], [24504, 25], [86550, 3], [86553, 1], [37850, 3], [37858, 5]]
#3 -> 4
GLORY_4 = [[47770, 1],  [34519, 1], [37820, 75], [37815, 100], [37847, 5], [20533, 1], [51512, 150], [37835, 4], [37836, 4], [37837, 4], [37812, 100], [37816, 100], [24512, 100], [86550, 4], [86554, 1], [86556, 1], [50643, 5], [37851, 5]]
#4 -> 5
GLORY_5 = [[47799, 1],  [34539, 1], [20503, 1], [37846, 5], [37819, 250], [51504, 200], [37818, 100], [37838, 5], [37839, 5], [37848, 5], [37955, 1500], [37012, 1], [24513, 100], [86550, 5], [86555, 1], [86557, 1], [50642, 5], [37849, 5]]
#5 -> 6
GLORY_6 = [[47771, 1],  [20513, 10], [37690, 25], [37850, 5], [37807, 500], [37808, 500], [37809, 350], [37810, 400], [37811, 200], [37812, 150], [37813, 600], [37814, 700], [37820, 500], [86750, 100], [37692, 1], [37680, 1], [37400, 10], [37401, 10]]
#6 -> 7
GLORY_7 = [[47772, 1],  [20523, 10], [37690, 25], [37850, 8], [37653, 5], [71960, 20], [71962, 20], [37691, 1], [37858, 500], [39203, 1000], [51512, 1000], [39202, 500], [37840, 10], [37841, 50], [37693, 100], [37694, 1], [37016, 2], [37872, 30]]
#7 -> 8
GLORY_8 = [[20553, 3],  [20533, 7], [37690, 25], [37850, 10], [37653, 10], [37018, 100], [37877, 3], [87102, 5], [37956, 4000], [38529, 1], [37413, 500], [37410, 500], [37411, 500], [87252, 200], [37693, 150], [37695, 1], [87210, 30], [37873, 30]]
#8 -> 9
GLORY_9 = [[20543, 2],  [20503, 3], [37690, 25], [37850, 10], [37653, 15], [37820, 500], [38519, 1], [24507, 2350], [24508, 2350], [24509, 650], [24510, 2350], [24511, 2350], [24512, 650], [24513, 1000], [37693, 200], [37696, 1], [87211, 30], [37874, 30]]
#9 -> 10
GLORY_10 = [[47777, 1],  [37690, 25], [37850, 10], [38509, 1], [37666, 5], [37019, 2000], [37020, 2000], [37021, 500], [86562, 1], [37976, 1500], [37682, 100], [87214, 100], [37415, 2], [37661, 2], [37693, 250], [37697, 1], [37876, 10], [37875, 30]]
#10 -> 11
GLORY_11 = [[37667, 1],  [29441, 1], [37653, 5], [37956, 10000], [51504, 10000], [51514, 5000], [37850, 30], [37849, 10], [36735, 100], [37851, 250], [37872, 200], [37016, 2], [37856, 300], [37874, 15], [37875, 25], [37841, 500], [36742, 500], [36781, 150]]
#11 -> 12
GLORY_12 = [[49521, 1],  [29442, 1], [51504, 10000], [37877, 10], [36522, 10000], [37654, 10], [39204, 10], [37961, 10000], [37840, 100], [86562, 1], [37960, 5000], [37680, 3], [87102, 10], [37873, 200], [86561, 500], [36770, 100], [36742, 2000], [36782, 200]]
#12 -> 13
GLORY_13 = [[49508, 1],  [29438, 1], [51504, 10000], [37654, 10], [37976, 5000], [37027, 3], [37661, 10], [37882, 30], [37881, 30], [37878, 30], [86562, 2], [38529, 1], [37667, 2], [37956, 10000], [35602, 500], [48529, 10000], [36742, 3000], [36783, 250]]
#13 -> 14
GLORY_14 = [[49510, 1],  [29432, 1], [51504, 10000], [37879, 30], [51514, 5000], [37841, 500], [37690, 50], [38519, 1], [36773, 100], [87214, 70], [37672, 50], [37849, 20], [37852, 500], [37664, 10], [37018, 400], [37877, 10], [36742, 3500], [36784, 300]]
#14 -> 15
GLORY_15 = [[36716, 1],  [49512, 1], [29437, 1], [36530, 2], [37654, 10], [38509, 1], [39509, 150], [86562, 2], [51504, 10000], [36734, 500], [36733, 300], [37663, 10], [48529, 10000], [48562, 10000], [70102, 10000], [48528, 10000], [36742, 4500], [36785, 400]]
#15 -> 16
GLORY_16 = [[84426, 500],  [51592, 5], [39721, 1], [36742, 5000], [37035, 5], [86562, 25], [87102, 50], [37680, 5], [37667, 10], [36771, 500], [37956, 20000], [39205, 25], [36730, 2], [0, 1], [0, 1], [0, 1], [0, 1], [0, 1]] 
#16 -> 17
GLORY_17 = [[51592, 10],  [84426, 500], [87103, 15], [84400, 20], [84217, 50], [84406, 100], [84410, 50], [84411, 50], [47819, 1], [36742, 6000], [37976, 25000], [37956, 15000], [36730, 2], [84547, 1], [0, 1], [0, 1], [0, 1], [0, 1]]
#17 -> 18
GLORY_18 = [[88759, 1],  [51592, 15], [84425, 1000], [84424, 3000], [84410, 100], [84411, 100],[84414, 100], [36742, 7000], [84217, 100], [84224, 75], [84406, 100], [37038, 1], [36734, 25000], [84400, 20], [0, 1], [0, 1], [0, 1], [0, 1]]
 #18 -> 19
GLORY_19 = [[51592, 20],  [84424, 5000], [84425, 2000], [84426, 550], [88719, 1], [84412, 75], [84413, 75], [84414, 100],[36742, 8000], [84218, 100], [84224, 125], [84406, 125], [37038, 1], [36734, 60000], [0, 1], [0, 1], [0, 1], [0, 1]]
#19 -> 20
GLORY_20 = [[87103, 15], [88788, 20], [51592, 20], [36730, 10], [88709, 1], [36742, 9000], [84412, 100], [84413, 100], [84415, 100], [84225, 150], [36730, 5], [84409, 1000], [84408, 800], [23400, 1], [0, 1], [0, 1], [0, 1], [0, 1]]
#20 -> 21
GLORY_21 = [[34580, 1], [86565, 1], [84403, 100], [39206, 2], [84400, 20], [87103, 20], [84401, 20], [84406, 130], [36734, 75000], [88435, 50], [88436, 50], [36517, 5000], [86562, 30], [37450, 10000], [84402, 25], [0, 1], [0, 1], [0, 1]]
#21 -> 22
GLORY_22 = [[88461, 1], [86565, 1], [84403, 150], [39206, 4], [84400, 30], [87103, 25], [84401, 25], [84406, 140], [84490, 50], [84491, 50], [84226, 100], [47535, 20], [37956, 30000], [84426, 500], [84402, 30], [0, 1], [0, 1], [0, 1]]
#22 -> 23
GLORY_23 = [[88466, 1], [86565, 1], [84403, 200], [39206, 6], [84400, 40], [87103, 30], [84401, 30], [84406, 150], [84494, 50], [84228, 100], [84490, 100], [84491, 100], [27799, 50], [84407, 50], [84402, 35], [0, 1], [0, 1], [0, 1]]
#23 -> 24
GLORY_24 = [[88467, 1], [86565, 1], [84403, 250], [39206, 8], [84400, 50], [87103, 35], [84401, 35], [84406, 160], [84494, 100], [84227, 100], [84492, 50], [84493, 50], [47537, 20], [84225, 100], [84402, 40], [0, 1], [0, 1], [0, 1]]
#24 -> 25
GLORY_25 = [[36479, 1], [88709, 1], [88719, 1], [88729, 1], [88739, 1], [88749, 1], [88759, 1], [86565, 1], [84403, 300], [39206, 10], [84400, 60], [87103, 40], [84401, 50], [84406, 170], [51592, 35], [84492, 100], [84493, 100], [84495, 100]]

#Bonus
BONUS_AFFECT = [[0, 0, 0, 0, 0, 0, 0], [2, 1, 2, 2, 0, 0, 0], [4, 2, 4, 4, 0, 0, 0], [6, 3, 6, 6, 0, 0, 0], [8, 4, 8, 8, 0, 0, 0], [10, 5, 10, 10, 0, 0, 0], [11, 5, 11, 11, 1, 1, 0], [11, 5, 11, 11, 3, 2, 0], [12, 5, 11, 11, 5, 3, 0], [12, 6, 12, 12, 8, 4, 0], [13, 7, 13, 13, 10, 5, 0], [15, 8, 15, 13, 12, 6, 0], [17, 8, 16, 14, 14, 6, 0], [19, 9, 17, 14, 16, 6, 0], [21, 10, 18, 14, 17, 6, 0], [25, 12, 20, 15, 25, 8, 0], [26, 13, 21, 16, 26, 8, 10], [27, 13, 22, 16, 27, 9, 20], [28, 14, 23, 17, 28, 9, 30], [29, 14, 24, 17, 29, 9, 40], [30, 15, 25, 18, 30, 9, 50], [31, 15, 26, 18, 31, 10, 60], [32, 15, 27, 18, 32, 10, 70], [33, 16, 28, 19, 33, 10, 80], [34, 16, 29, 19, 34, 11, 90], [35, 17, 30, 20, 35, 12, 100]]

#Price
PRICE_COUNT = [[100, 135000], [270, 180000], [450, 225000], [900, 270000], [1350, 324000], [1800, 333000], [2250, 342000], [2700, 351000], [3600, 360000], [6000, 380000], [7000, 400000], [8000, 500000], [9000, 625000], [11000, 750000], [11000, 1500000], [14000, 1750000], [17000, 1900000], [20000, 2000000], [23000, 2250000], [26000, 2500000], [45000, 3000000], [50000, 3250000], [60000, 3500000], [70000, 3800000], [90000, 4000000], [0, 0]]
START_WIDTH = 290
START_HEIGHT = 450+43

QUEST_16_NAME = ["Pokonaj W³adców (Mapa Piek. Pustynia)", "Zniszcz Metiny (Mapa Piek. Pustynia)", "Wykonuj Wyprawy (Jaskinia Zniszczenia)", "Pokonaj stwory (Mapy)"]
QUEST_16_COUNTER = [50, 50, 50, 10000]

QUEST_17_NAME = ["Pokonaj W³adców (Mapa Las Wiatru)", "Zniszcz Metiny (Mapa Las Wiatru)", "Wykonuj Wyprawy (Jaskinia Zniszczenia)", "Pokonaj stwory (Mapa Las Wiatru)"]
QUEST_17_COUNTER = [200, 200, 50, 50000]

QUEST_18_NAME = ["Pokonaj W³adców (Mapa Las Wiatru)", "Zniszcz Metiny (Mapa Las Wiatru)", "Wykonuj Wyprawy (Szczyt Wiatru)", "Pokonaj stwory (Mapa Las Wiatru)"]
QUEST_18_COUNTER = [250, 250, 200, 60000]

QUEST_19_NAME = ["Pokonaj W³adców (Mapa Ska³a B³yskawicy)", "Zniszcz Metiny (Mapa Ska³a B³yskawicy)", "Wykonuj Wyprawy (Szczyt Wiatru)", "Pokonaj stwory (Mapa Ska³a B³yskawicy)"]
QUEST_19_COUNTER = [300, 300, 300, 75000]

QUEST_20_NAME = ["Pokonaj W³adców (Mapa Ska³a B³yskawicy)", "Zniszcz Metiny (Mapa Ska³a B³yskawicy)", "Wykonuj Wyprawy (Szczyt B³yskawicy)", "Pokonaj stwory (Mapa Ska³a B³yskawicy)"]
QUEST_20_COUNTER = [350, 350, 350, 100000]

QUEST_21_NAME = ["Pokonaj W³adców (Mapa Ska³a B³yskawicy)", "Zniszcz Metiny (Mapa Ska³a B³yskawicy)", "Wykonuj Wyprawy (Szczyt B³yskawicy)", "Pokonaj stwory (Mapa Ska³a B³yskawicy)"]
QUEST_21_COUNTER = [100, 100, 100, 25000]

QUEST_22_NAME = ["Pokonaj W³adców (Mapa Mroczne Zgliszcza)", "Zniszcz Metiny (Mapa Mroczne Zgliszcza)", "Wykonuj Wyprawy (Szczyt B³yskawicy)", "Pokonaj stwory (Mapa Mroczne Zgliszcza)"]
QUEST_22_COUNTER = [50, 50, 50, 10000]

QUEST_23_NAME = ["Pokonaj W³adców (Mapa Mroczne Zgliszcza)", "Zniszcz Metiny (Mapa Mroczne Zgliszcza)", "Wykonuj Wyprawy (Œwi¹tynia Cienia)", "Pokonaj stwory (Mapa Mroczne Zgliszcza)"]
QUEST_23_COUNTER = [200, 200, 200, 50000]

QUEST_24_NAME = ["Pokonaj W³adców (Mapa Kraina Œwiat³a)", "Zniszcz Metiny (Mapa Kraina Œwiat³a)", "Wykonuj Wyprawy (Œwi¹tynia Cienia)", "Pokonaj stwory (Mapa Kraina Œwiat³a)"]
QUEST_24_COUNTER = [300, 300, 300, 60000]

QUEST_25_NAME = ["Pokonaj W³adców (Mapa Kraina Œwiat³a)", "Zniszcz Metiny (Mapa Kraina Œwiat³a)", "Wykonuj Wyprawy (Dolina Œwiat³a)", "Pokonaj stwory (Mapa Kraina Œwiat³a)"]
QUEST_25_COUNTER = [350, 350, 350, 70000]

QUEST_26_NAME = ["Brak Zadania", "Brak Zadania", "Brak Zadania", "Brak Zadania"]
QUEST_26_COUNTER = [0, 0, 0, 0]

class NewLevelGui(ui.ScriptWindow):
	def __init__(self):
		ui.ScriptWindow.__init__(self)
		self.isLoaded = 0
		self.titleBar = None
		self.items_tab = []
		self.check_glory_time = 0
		self.current_items = []
		self.glory_level = 0
		self.quest_counter = [0, 0, 0, 0]
		self.tab_quest_name = []
		self.tab_quest_count = []
		self.tab_quest_reward = []
		self.misstionBoard = {}
		self.emptyExpBoard = {}
		self.maxExpBoard = {}
		self.textMissionBoard = {}
		self.textQuestName = {}

	def __del__(self):
		ui.ScriptWindow.__del__(self)

	def Destroy(self):
		self.ClearDictionary()
		self.titleBar = None

	def LoadWindow(self):
		if self.isLoaded:
			return
		
		self.isLoaded = 1
		
		try:
			pyScrLoader = ui.PythonScriptLoader()
			pyScrLoader.LoadScriptFile(self, "UIScript/new_level.py")
			
		except:
			import exception
			exception.Abort("NewLevelGui.LoadDialog.LoadScript")
		
		try:
			self.titleBar = self.GetChild("TitleBar")
			self.CreateButton = self.GetChild("CreateButton")	
			
			self.slot_new_level = self.GetChild("slot_new_level")
			self.GloryLevelBG = self.GetChild("glory_bg")
			self.board = self.GetChild("board")
			self.slot_new_level = self.GetChild("slot_new_level")
			self.TitleName = self.GetChild("TitleName")

			self.CreateButton.SetEvent(ui.__mem_func__(self.OnClickButton))
			self.CreateButton.ShowToolTip = ui.safe_arg_call(self.OnOverInButton)	
			self.CreateButton.HideToolTip = ui.__mem_func__(self.OverOutButton)
			
			self.slot_items = self.GetChild2("slot_items")
			self.slot_items.SetOverInItemEvent(ui.__mem_func__(self.OnOverInItem))
			self.slot_items.SetOverOutItemEvent(ui.__mem_func__(self.OnOverOutItem))
			
			#Price Text
			self.price_text_1 = self.GetChild("price_text_1_value")
			self.price_text_2 = self.GetChild("price_text_2_value")
			
			self.price_text_1a = self.GetChild("price_text_1")
			self.price_text_2a = self.GetChild("price_text_2")
			
			#Bonus Text
			self.bonus_text_1 = self.GetChild("bonus_text_1")
			self.bonus_text_2 = self.GetChild("bonus_text_2")
			self.bonus_text_3 = self.GetChild("bonus_text_3")
			self.bonus_text_4 = self.GetChild("bonus_text_4")
			self.bonus_text_5 = self.GetChild("bonus_text_5")
			self.bonus_text_6 = self.GetChild("bonus_text_6")
			self.bonus_text_7 = self.GetChild("bonus_text_7")
			
			self.GloryLevelText = ui.TextLine()
			self.GloryLevelText.SetParent(self.slot_new_level)
			self.GloryLevelText.SetFontName("Tahoma:17")
			self.GloryLevelText.SetPackedFontColor(0xFF77b3d0)
			self.GloryLevelText.SetOutLineColor(0.46, 0.7, 0.81, 0.4)
			self.GloryLevelText.SetOutline()
			self.GloryLevelText.SetFeather(FALSE)
			self.GloryLevelText.SetWindowHorizontalAlignCenter()
			self.GloryLevelText.SetHorizontalAlignCenter()
			self.GloryLevelText.SetPosition(0, 3)
			self.GloryLevelText.Show()
			
			# self.test = ui.ExpandedImageBox()
			# self.test.SetParent(self)
			# self.test.LoadImage("test.png")
			# self.test.SetPosition(400, 100)
			# self.test.SetPriceImage(60)
			# self.test.SetStartPriceImage(15)
			# self.test.Show()
			
			# self.test2 = ui.ExpandedImageBox()
			# self.test2.SetParent(self)
			# self.test2.LoadImage("test.png")
			# self.test2.SetPosition(450, 100)
			# self.test2.SetPriceImage(60)
			# self.test2.SetStartPriceImage(1)
			# self.test2.Show()
			
			# self.test3 = ui.ExpandedImageBox()
			# self.test3.SetParent(self)
			# self.test3.LoadImage("test.png")
			# self.test3.SetPosition(500, 100)
			# self.test3.SetPriceImage(60)
			# self.test3.SetStartPriceImage(10)
			# self.test3.Show()
	
		except:
			import exception
			exception.Abort("NewLevelGui.LoadDialog.BindObject")

		self.titleBar.SetCloseEvent(ui.__mem_func__(self.Close))
		# self.titleBar.CheckButtonShow()
		
		self.toolTipButton = uiToolTip.ToolTip()
		self.toolTipButton.Hide()
		
		self.tooltipItem = None

	def SetItemToolTip(self, itemTooltip):
		self.tooltipItem = itemTooltip

	def Open(self, level):
		self.glory_level = int(level)
		self.LoadWindow()
		self.SetCenterPosition()
		self.UpdateGloryInformation(level)
		self.UpdateSlotColor()
		if level > 14:
			self.ResizeWindow(level)
		self.Show()
		
	def ResizeWindow(self, level):
		self.GloryLevelBG.LoadImage("d:/ymir work/ui/gui_graphic/new_level/bg.png")
		self.SetSize(START_WIDTH+275, START_HEIGHT+50)
		self.board.SetSize(START_WIDTH+275, START_HEIGHT+50)
		self.titleBar.SetWidth(275+275)
		self.TitleName.SetPosition(-8, 2)
		self.slot_new_level.SetPosition(5-140, 34)
		self.CreateButton.SetPosition(60, 450)
		self.slot_items.SetPosition(39, 278)

		self.price_text_1.SetPosition(160+12, 370+19)
		self.price_text_1a.SetPosition(55+12, 370+19)
		self.price_text_2.SetPosition(150+12, 388+19)
		self.price_text_2a.SetPosition(55+12, 388+19)

		self.UpdateTab(level)
		
	def UpdateTab(self, level):
		if level == 15:
			self.tab_quest_name = QUEST_16_NAME
			self.tab_quest_count = QUEST_16_COUNTER
		elif level == 16:
			self.tab_quest_name = QUEST_17_NAME
			self.tab_quest_count = QUEST_17_COUNTER
		elif level == 17:
			self.tab_quest_name = QUEST_18_NAME
			self.tab_quest_count = QUEST_18_COUNTER
		elif level == 18:
			self.tab_quest_name = QUEST_19_NAME
			self.tab_quest_count = QUEST_19_COUNTER
		elif level == 19:
			self.tab_quest_name = QUEST_20_NAME
			self.tab_quest_count = QUEST_20_COUNTER
		elif level == 20:
			self.tab_quest_name = QUEST_21_NAME
			self.tab_quest_count = QUEST_21_COUNTER
		elif level == 21:
			self.tab_quest_name = QUEST_22_NAME
			self.tab_quest_count = QUEST_22_COUNTER
		elif level == 22:
			self.tab_quest_name = QUEST_23_NAME
			self.tab_quest_count = QUEST_23_COUNTER
		elif level == 23:
			self.tab_quest_name = QUEST_24_NAME
			self.tab_quest_count = QUEST_24_COUNTER
		elif level == 24:
			self.tab_quest_name = QUEST_25_NAME
			self.tab_quest_count = QUEST_25_COUNTER
		elif level == 25:
			self.tab_quest_name = QUEST_26_NAME
			self.tab_quest_count = QUEST_26_COUNTER
		
	def LoadCategory(self):
		for i in xrange(4):
			self.misstionBoard[i], self.emptyExpBoard[i], self.maxExpBoard[i], self.textQuestName[i], self.textMissionBoard[i] = ui.MakeGloryLevel(self, i, self.quest_counter[i], self.tab_quest_count[i], self.tab_quest_name[i])
			self.misstionBoard[i].Show()

			if self.quest_counter[i] >= self.tab_quest_count[i]:
				self.maxExpBoard[i].SetPercentage(1, 1)
			else:
				self.maxExpBoard[i].SetPercentage(self.quest_counter[i], self.tab_quest_count[i])

	def GloryQuestUpdateSend(self, v1, v2, v3, v4):
		if self.glory_level >= 15:
			self.quest_counter = [v1, v2, v3, v4]
			self.LoadCategory()
		
	def UpdateItemsTab(self, level):
		if level == 0:
			self.items_tab = GLORY_1
		elif level == 1:
			self.items_tab = GLORY_2
		elif level == 2:
			self.items_tab = GLORY_3
		elif level == 3:
			self.items_tab = GLORY_4
		elif level == 4:
			self.items_tab = GLORY_5
		elif level == 5:
			self.items_tab = GLORY_6
		elif level == 6:
			self.items_tab = GLORY_7
		elif level == 7:
			self.items_tab = GLORY_8
		elif level == 8:
			self.items_tab = GLORY_9
		elif level == 9:
			self.items_tab = GLORY_10
		elif level == 10:
			self.items_tab = GLORY_11
		elif level == 11:
			self.items_tab = GLORY_12
		elif level == 12:
			self.items_tab = GLORY_13
		elif level == 13:
			self.items_tab = GLORY_14
		elif level == 14:
			self.items_tab = GLORY_15
		elif level == 15:
			self.items_tab = GLORY_16
		elif level == 16:
			self.items_tab = GLORY_17
		elif level == 17:
			self.items_tab = GLORY_18
		elif level == 18:
			self.items_tab = GLORY_19
		elif level == 19:
			self.items_tab = GLORY_20
		elif level == 20:
			self.items_tab = GLORY_21
		elif level == 21:
			self.items_tab = GLORY_22
		elif level == 22:
			self.items_tab = GLORY_23
		elif level == 23:
			self.items_tab = GLORY_24
		elif level == 24:
			self.items_tab = GLORY_25
			
		self.current_items = self.items_tab[:]
		
	def UpdateSlotColor(self):
		for i in xrange(len(self.current_items)):
			(vnum, count) = self.current_items[i]
			player_count = qu_player.GetItemCountByVnum(vnum)
			if player_count >= count:
				self.slot_items.DisableSlotHighlightedRed(i)
				self.slot_items.SetSlotHighlightedGreeen(i)
			else:
				self.slot_items.DisableSlotHighlightedGreen(i)
				self.slot_items.SetSlotHighlightedRed(i)
		
	def OnLoop(self):	
		if self.check_glory_time < qu_app.GetGlobalTime():
			self.check_glory_time = qu_app.GetGlobalTime()+5000
			self.UpdateSlotColor()

	def ResizeGui(self, type):
		if type == 0:
			self.GloryLevelBG.LoadImage("d:/ymir work/ui/new_level_max.png")
			self.CreateButton.Hide()
			self.slot_items.Hide()
			self.price_text_1.Hide()
			self.price_text_2.Hide()
			self.price_text_1a.Hide()
			self.price_text_2a.Hide()
			self.SetSize(START_WIDTH, START_HEIGHT-200)
			self.board.SetSize(START_WIDTH, START_HEIGHT-200)
		else:
			self.GloryLevelBG.LoadImage("d:/ymir work/ui/new_level.png")
			self.CreateButton.Show()
			self.slot_items.Show()
			self.price_text_1.Show()
			self.price_text_2.Show()
			self.price_text_1a.Show()
			self.price_text_2a.Show()
			self.SetSize(START_WIDTH, START_HEIGHT)
			self.board.SetSize(START_WIDTH, START_HEIGHT)
			
	def BonusUpdate(self, level):
		(bonus_1, bonus_2, bonus_3, bonus_4, bonus_5, bonus_6, bonus_7) = BONUS_AFFECT[level]
		self.bonus_text_1.SetText(localeInfo.GLORY_LEVEL_BONUS_1 + str(bonus_1) + "%")
		self.bonus_text_2.SetText(localeInfo.GLORY_LEVEL_BONUS_2 + str(bonus_2) + "%")
		self.bonus_text_3.SetText(localeInfo.GLORY_LEVEL_BONUS_3 + str(bonus_3) + "%")
		self.bonus_text_4.SetText(localeInfo.GLORY_LEVEL_BONUS_4 + str(bonus_4) + "%")
		if bonus_5 != 0:
			self.bonus_text_5.SetText(localeInfo.GLORY_LEVEL_BONUS_5 + str(bonus_5) + "%")
		if bonus_6 != 0:
			self.bonus_text_6.SetText(localeInfo.GLORY_LEVEL_BONUS_6 + str(bonus_6) + "%")
		if bonus_7 != 0:
			self.bonus_text_7.SetText(localeInfo.GLORY_LEVEL_BONUS_7 + str(bonus_7) + "%")
		
	def UpdateGloryInformation(self, level):
		self.GloryLevelText.SetText(str(level))
		self.glory_level = level
		
		self.BonusUpdate(level)

		if level < 15:
			if level == 25:
				self.ResizeGui(0)
			else:
				self.ResizeGui(1)
				self.UpdateItemsTab(level)
		else:
			self.UpdateItemsTab(level)
			self.UpdateTab(level)
			self.LoadCategory()


		if level != 25:
			for i in xrange(len(self.items_tab)):
				(vnum, count) = self.items_tab[i]
				self.slot_items.SetItemSlot(i, vnum, count)
					
			#Price Value
			(won, pe) = PRICE_COUNT[level]
			self.price_text_1.SetText(localeInfo.NumberToMoneyStringUnitIcon(won, "|Especial/won_icon|e"))
			self.price_text_2.SetText(localeInfo.NumberToMoneyStringUnitIcon(pe, "|Especial/av_points|e"))
			self.UpdateSlotColor()
		
	def Close(self):
		self.Hide()
		
	def OnClickButton(self):
		qu_net.GetPetLevelWithServer("/glory_level levelup")
		if self.toolTipButton:
			self.toolTipButton.HideToolTip()

	def OnOverInItem(self, selectedSlotPos):
		self.tooltipItem.ClearToolTip()
		(vnum, count) = self.items_tab[selectedSlotPos]
		self.tooltipItem.SetItemToolTip(vnum)
		self.tooltipItem.HideToolTip()
		if self.tooltipItem:
			self.tooltipItem.ShowToolTip()

	def OnOverOutItem(self):
		if self.tooltipItem:
			self.tooltipItem.HideToolTip()

	def OnOverInButton(self):
		self.toolTipButton.ClearToolTip()
		self.toolTipButton.AppendTextLine(localeInfo.GLORY_LEVEL_BUTTON_TOOLTIP % (self.glory_level+1)) 
		self.toolTipButton.Show()

	def OverOutButton(self):
		self.toolTipButton.Hide()

	def OnPressEscapeKey(self):
		self.Close()
		return True
