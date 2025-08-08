import lines as ui
import qu_net
import qu_item, qu_chat
import qu_player
import localeInfo
import wndMgr
import uiToolTip, uiCommon

QUEST_1_NAME = ["Pokonuj bossy z map (musisz mieæ drop)", "Pokonuj metiny z map (musisz mieæ drop)", "Wykonuj wyprawy 61+", "Pokonaj 100.000 stworów poza wypraw¹", "Ukoñcz wyprawê mroczny smok", "Wytwórz 20x Leg. KD", "Wytwórz 5x Deser Owocowy", "Oddaj 50 Won", "Oddaj 1x Platynowy Kamieñ", "Oddaj dusze mroku poz. 10"]
QUEST_1_COUNTER = [100, 100, 200, 100000, 10, 20, 5, 1, 1, 1]
QUEST_1_REWARD = [[24460, 200], [37024, 10], [71150, 1], [86590, 30], [86797, 1], [37672, 2], [39204, 1]]

QUEST_2_NAME = ["Pokonuj bossy z map (musisz mieæ drop)", "Pokonuj metiny z map (musisz mieæ drop)", "Wykonuj wyprawy 60+", "Pokonaj 100.000 stworów poza wypraw¹", "Ukoñcz wyprawê Ruiny Skorpiona", "Wytwórz 30x Leg. KD", "Wytwórz 10x Deser Owocowy", "Oddaj 100 Won", "Oddaj 1x Platynowy Kamieñ", "Oddaj Magiczne Wzm. Amuletu"]
QUEST_2_COUNTER = [100, 100, 200, 100000, 10, 30, 10, 1, 1, 1]
QUEST_2_REWARD = [[86797, 2], [37672, 4], [71150, 1], [87102, 5], [37012, 10], [39204, 5], [87214, 5]]

QUEST_3_NAME = ["Pokonuj bossy z map (musisz mieæ drop)", "Pokonuj metiny z map (musisz mieæ drop)", "Wykonuj wyprawy poz. chwa³y 5+", "Pokonaj 100.000 stworów poza wypraw¹", "Ukoñcz wyprawê Komnaty Chaosu", "Wytwórz 40x Leg. KD", "Wytwórz 15x Deser Owocowy", "Oddaj 150 Won", "Oddaj 2x Platynowy Kamieñ", "Oddaj dusze trucizny poz. 10"]
QUEST_3_COUNTER = [80, 80, 200, 100000, 10, 40, 15, 1, 1, 1]
QUEST_3_REWARD = [[86797, 4], [37672, 8], [71150, 1], [87102, 10], [37016, 5], [37027, 2], [39204, 15]]

QUEST_4_NAME = ["Pokonuj stwory (Piekielne Ziemie)", "Pokonuj stwory (Piekielna Pustynia)", "Pokonuj W³adców (Piekielne Ziemie)", "Pokonuj W³adców (Piekielna Pustynia)", "Niszcz Metiny (Piekielne Ziemie)", "Niszcz Metiny (Piekielna Pustynia)", "Ukoñcz Ogniste Komnaty", "Ukoñcz Komnaty Ciemnoœci", "Ukoñcz Piek³o", "Oddaj 200 Won"]
QUEST_4_COUNTER = [30000, 30000, 300, 300, 300, 300, 200, 200, 200, 1]
QUEST_4_REWARD = [[37878, 25], [37881, 25], [37882, 25], [36742, 25]]

QUEST_5_NAME = ["Osi¹gnij 210 poziom postaci", "Ulepsz Przedmioty Piekielnych Wrót do +9", "Stwórz Szarfê 30%", "Ulepsz wêdkê lub kilof do +9", "Stwórz Rubinowe Trofea", "Osi¹gnij 10 poziom chwa³y", "Ukoñcz przepustkê bojow¹", "Ulepsz Smoczy Kamieñ do +9", "Za³ó¿ na sta³e relikty", "Stwórz Mistyczne Kamienie"]
QUEST_5_COUNTER = [1, 5, 1, 1, 3, 1, 1, 1, 5, 3]
QUEST_5_REWARD = [[86797, 5], [37672, 5], [86562, 5], [37027, 5], [37035, 3]]

QUEST_6_NAME = ["Wykonuj Jaskinie Zniszczenia", "Oddaj 20 x Burzowy Kamieñ", "Oddaj 100 x Skrz. Króla Zniszczenia", "Oddaj 500 x Od³amek Energii", "Odaj 10.000 Runê Œwiat³a", "Oddaj 5 x Serce Zwierzaka", "Oddaj 150 x Burzowy Medal", "Oddaj 25 x Deser Owocowy", "Oddaj 25.000 Won", "Oddaj 10 x Kupon PE (10.000)"]
QUEST_6_COUNTER = [100, 1, 1, 1, 1, 1, 1, 1, 1, 1]
QUEST_6_REWARD = [[84403, 50], [84404, 10], [84405, 10], [84407, 10]]

QUEST_7_NAME = ["Pokonaj 50x Pajêczyca Wiatru", "Pokonaj 50x Metin Lasu Wiatru", "Pokonaj 50x Królowa Stelyia", "Pokonaj 50x Metin Ska³y B³yskawicy", "Pokonaj 100x Tytan Wiatru", "Pokonaj 100x Rainen Król B³ysku", "Oddaj 150x Ostateczny Kamieñ Zwierzaka", "Oddaj 50x Deser Wielowocowy", "Oddaj 70.000 Won", "Oddaj 300x Pusta Fiolka"]
QUEST_7_COUNTER = [50, 50, 50, 50, 100, 100, 1, 1, 1, 1]
QUEST_7_REWARD = [[84403, 200], [37038, 1], [84406, 50], [84407, 25], [36742, 800], [36740, 3], [36741, 25], [51592, 5]]

ALL_QUEST_REWARD = ["Odblokowuje wejœcie na wyprawê Morski Statek", "Odblokuje wejœcie na wyprawê Wyspa Ma³p", "Odblokowuje wejœcie na mape Piekielne Ziemie", "Odblokowuje wejœcie na mape Piekielna Pustynia", "Nagroda g³ówna za wykonanie wszystkich zadañ akademii", "Odblokowuje wejœcie na mapy 16+ poziom chwa³y", "Odblokowuje wejœcie na mapy 20+ poziom chwa³y"]
ALL_QUEST_TITLE = ["Zadania: Piekielne Wrota (Lv. 150)", "Zadania: Piekielne Wrota (Lv. 151+)", "Zadania: Piekielne Wrota (Lv. 201+)", "Zadania: Piekielna Pustynia", "Zadania Akademii", "Zadania Wiatru i B³yskawicy", "Zadania Mroku i Œwiat³a"]
GROUP_ITEM_QUEST = [5, 7, 10]

class FireQuest(ui.ScriptWindow):
	def __init__(self):
		ui.ScriptWindow.__init__(self)
		self.isLoaded = 0
		self.misstionBoard = {}
		self.emptyExpBoard = {}
		self.maxExpBoard = {}
		self.textMissionBoard = {}
		self.textQuestName = {}
		self.textSpecialButton = {}
		self.textdropButton = {}
		self.quest_counter = [0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
		self.category_id = -1
		self.titleBar = None
		self.tables_check = None
		self.quest_count = None
		self.quest_state = None
		self.type_gui = 0
		self.tab_quest_name = []
		self.tab_quest_count = []
		self.tab_quest_reward = []
		self.type_image = 0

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
			pyScrLoader.LoadScriptFile(self, "UIScript/fire_quest.py")
			
		except:
			import exception
			exception.Abort("FireQuest.LoadDialog.LoadScript")
		
		try:
			self.titleBar = self.GetChild("TitleBar")
			self.FinalRewards = self.GetChild("FinalRewards")
			self.ButtonReward = self.GetChild("ButtonReward")
			self.TitleName = self.GetChild("TitleName")
			self.Fire_image = self.GetChild("Fire_image")
		except:
			import exception
			exception.Abort("FireQuest.LoadDialog.BindObject")

		self.titleBar.SetCloseEvent(ui.__mem_func__(self.Close))
		
		self.toolTipButton = uiToolTip.ToolTip()
		self.toolTipButton.Hide()
		
		self.ButtonReward.ShowToolTip = ui.safe_arg_call(self.OverInButtonSpecial, 1)	
		self.ButtonReward.HideToolTip = ui.__mem_func__(self.OverOutButton)
		
	def UpdateGraphic(self, type):
		if type == 0:
			self.Fire_image.LoadImage("d:/ymir work/ui/gui_graphic/fire_gui/bg.png")
			self.ButtonReward.SetUpVisual("d:/ymir work/ui/gui_graphic/fire_gui/icon.png")
			self.ButtonReward.SetOverVisual("d:/ymir work/ui/gui_graphic/fire_gui/icon.png")
			self.ButtonReward.SetDownVisual("d:/ymir work/ui/gui_graphic/fire_gui/icon.png")
			self.FinalRewards.SetPosition(90, 486)
		elif type == 1:
			self.Fire_image.LoadImage("d:/ymir work/ui/gui_graphic/desert_gui/bg.png")
			self.ButtonReward.SetUpVisual("d:/ymir work/ui/gui_graphic/fire_gui/icon.png")
			self.ButtonReward.SetOverVisual("d:/ymir work/ui/gui_graphic/fire_gui/icon.png")
			self.ButtonReward.SetDownVisual("d:/ymir work/ui/gui_graphic/fire_gui/icon.png")
			self.FinalRewards.SetPosition(80, 486)
		elif type == 2:
			self.Fire_image.LoadImage("d:/ymir work/ui/gui_graphic/event_quest/bg.png")
			self.ButtonReward.SetUpVisual("d:/ymir work/ui/gui_graphic/event_quest/icon.png")
			self.ButtonReward.SetOverVisual("d:/ymir work/ui/gui_graphic/event_quest/icon.png")
			self.ButtonReward.SetDownVisual("d:/ymir work/ui/gui_graphic/event_quest/icon.png")
			self.FinalRewards.SetPosition(80, 465)
		elif type == 5:
			self.Fire_image.LoadImage("d:/ymir work/ui/gui_graphic/24_quest/bg.png")
			self.ButtonReward.SetUpVisual("d:/ymir work/ui/gui_graphic/24_quest/icon.png")
			self.ButtonReward.SetOverVisual("d:/ymir work/ui/gui_graphic/24_quest/icon.png")
			self.ButtonReward.SetDownVisual("d:/ymir work/ui/gui_graphic/24_quest/icon.png")
			self.FinalRewards.SetPosition(80, 490)
		elif type == 6:
			self.Fire_image.LoadImage("d:/ymir work/ui/gui_graphic/24_quest2/bg.png")
			self.ButtonReward.SetUpVisual("d:/ymir work/ui/gui_graphic/24_quest2/icon.png")
			self.ButtonReward.SetOverVisual("d:/ymir work/ui/gui_graphic/24_quest2/icon.png")
			self.ButtonReward.SetDownVisual("d:/ymir work/ui/gui_graphic/24_quest2/icon.png")
			self.FinalRewards.SetPosition(80, 490)
		self.type_image = type
		
	def UpdateTab(self):
		if self.type_gui == 0:
			self.tab_quest_name = QUEST_1_NAME
			self.tab_quest_count = QUEST_1_COUNTER
			self.tab_quest_reward = QUEST_1_REWARD
		elif self.type_gui == 1:
			self.tab_quest_name = QUEST_2_NAME
			self.tab_quest_count = QUEST_2_COUNTER
			self.tab_quest_reward = QUEST_2_REWARD
		elif self.type_gui == 2:
			self.tab_quest_name = QUEST_3_NAME
			self.tab_quest_count = QUEST_3_COUNTER
			self.tab_quest_reward = QUEST_3_REWARD
		elif self.type_gui == 3:
			self.tab_quest_name = QUEST_4_NAME
			self.tab_quest_count = QUEST_4_COUNTER
			self.tab_quest_reward = QUEST_4_REWARD
		elif self.type_gui == 4:
			self.tab_quest_name = QUEST_5_NAME
			self.tab_quest_count = QUEST_5_COUNTER
			self.tab_quest_reward = QUEST_5_REWARD
		elif self.type_gui == 5:
			self.tab_quest_name = QUEST_6_NAME
			self.tab_quest_count = QUEST_6_COUNTER
			self.tab_quest_reward = QUEST_6_REWARD
		elif self.type_gui == 6:
			self.tab_quest_name = QUEST_7_NAME
			self.tab_quest_count = QUEST_7_COUNTER
			self.tab_quest_reward = QUEST_7_REWARD

	def LoadCategory(self):
		for i in xrange(10):
			self.misstionBoard[i], self.emptyExpBoard[i], self.maxExpBoard[i], self.textQuestName[i], self.textMissionBoard[i], self.textdropButton[i], self.textSpecialButton[i] = ui.MakeFireButton(self, i, self.quest_counter[i], self.tab_quest_count[i], self.tab_quest_name[i], self.type_image)
			self.misstionBoard[i].Show()

			type_desc = 0
			if i == 4:
				type_desc = 2
			self.textSpecialButton[i].ShowToolTip = ui.safe_arg_call(self.OverInButtonSpecial, type_desc)	
			self.textSpecialButton[i].HideToolTip = ui.__mem_func__(self.OverOutButton)
			self.textSpecialButton[i].SetEvent(ui.__mem_func__(self.ClickButton), i)
			
			self.textdropButton[i].ShowToolTip = ui.safe_arg_call(self.OverInButtonReward, i)	
			self.textdropButton[i].HideToolTip = ui.__mem_func__(self.OverOutButton)
			self.textdropButton[i].SetEvent(ui.__mem_func__(self.ClickButton2), i)

			if self.quest_counter[i] >= self.tab_quest_count[i]:
				self.maxExpBoard[i].SetPercentage(1, 1)
			else:
				self.maxExpBoard[i].SetPercentage(self.quest_counter[i], self.tab_quest_count[i])
				
	def ClickButton(self, i):
		questInfo = uiCommon.QuestionDialog2()
		questInfo.SetText1("Czy chcesz wykonaæ cel zadania?")
		questInfo.SetText2("Przedmioty zabierane s¹ z najbli¿szych slotów")
		questInfo.SetAcceptEvent(lambda arg=TRUE: self.OnClickInfo(arg))
		questInfo.SetCancelEvent(lambda arg=FALSE: self.OnClickInfo(arg))
		questInfo.Open()
		self.questInfo = questInfo
		self.questInfo.index = i
		
	def ClickButton2(self, i):
		qu_net.GetPetLevelWithServer("/fire_event_reward %d" % (i))

	def OnClickInfo(self, arg):
		self.questInfo.Hide()
		if arg:
			qu_net.GetPetLevelWithServer("/fire_give_item_quest %d %d" % (self.type_gui, self.questInfo.index))
			
	def OverInButtonReward(self, arg):	
		self.toolTipButton.ClearToolTip()
		self.toolTipButton.AppendTextLine("Nagroda za zadanie", 0xFF448f95)
		self.toolTipButton.AppendHorizontalLine()
		if arg == 0:
			self.toolTipButton.AppendTextLine("%s |cffeccf98[x%d]|h|r" % (str(qu_item.GetItemNameByVnum(39204)), 20))
			self.toolTipButton.AppendTextLine("%s |cffeccf98[x%d]|h|r" % (str(qu_item.GetItemNameByVnum(87102)), 25))
		elif arg == 1:
			self.toolTipButton.AppendTextLine("%s |cffeccf98[x%d]|h|r" % (str(qu_item.GetItemNameByVnum(39205)), 10))
			self.toolTipButton.AppendTextLine("%s |cffeccf98[x%d]|h|r" % (str(qu_item.GetItemNameByVnum(36742)), 50))
		elif arg == 2:
			self.toolTipButton.AppendTextLine("%s |cffeccf98[x%d]|h|r" % (str(qu_item.GetItemNameByVnum(48530)), 800))
			self.toolTipButton.AppendTextLine("%s |cffeccf98[x%d]|h|r" % (str(qu_item.GetItemNameByVnum(49940)), 200))
		elif arg == 3:
			self.toolTipButton.AppendTextLine("%s |cffeccf98[x%d]|h|r" % (str(qu_item.GetItemNameByVnum(24453)), 5))
			self.toolTipButton.AppendTextLine("%s |cffeccf98[x%d]|h|r" % (str(qu_item.GetItemNameByVnum(24454)), 5))
		elif arg == 4:
			self.toolTipButton.AppendTextLine("%s |cffeccf98[x%d]|h|r" % (str(qu_item.GetItemNameByVnum(24499)), 150))
			self.toolTipButton.AppendTextLine("%s |cffeccf98[x%d]|h|r" % (str(qu_item.GetItemNameByVnum(36730)), 2))
		elif arg == 5:
			self.toolTipButton.AppendTextLine("%s |cffeccf98[x%d]|h|r" % (str(qu_item.GetItemNameByVnum(87251)), 25))
			self.toolTipButton.AppendTextLine("%s |cffeccf98[x%d]|h|r" % (str(qu_item.GetItemNameByVnum(87250)), 25))
		elif arg == 6:
			self.toolTipButton.AppendTextLine("%s |cffeccf98[x%d]|h|r" % (str(qu_item.GetItemNameByVnum(24460)), 150))
			self.toolTipButton.AppendTextLine("%s |cffeccf98[x%d]|h|r" % (str(qu_item.GetItemNameByVnum(36740)), 3))
		elif arg == 7:
			self.toolTipButton.AppendTextLine("%s |cffeccf98[x%d]|h|r" % (str(qu_item.GetItemNameByVnum(37653)), 15))
			self.toolTipButton.AppendTextLine("%s |cffeccf98[x%d]|h|r" % (str(qu_item.GetItemNameByVnum(51525)), 25))
		elif arg == 8:
			self.toolTipButton.AppendTextLine("%s |cffeccf98[x%d]|h|r" % (str(qu_item.GetItemNameByVnum(37672)), 1))
			self.toolTipButton.AppendTextLine("%s |cffeccf98[x%d]|h|r" % (str(qu_item.GetItemNameByVnum(86797)), 1))
		elif arg == 9:
			self.toolTipButton.AppendTextLine("%s |cffeccf98[x%d]|h|r" % (str(qu_item.GetItemNameByVnum(36743)), 35))
			self.toolTipButton.AppendTextLine("%s |cffeccf98[x%d]|h|r" % (str(qu_item.GetItemNameByVnum(36741)), 15))
		self.toolTipButton.AppendTextLine("Naciœnij aby odebraæ nagrodê", 0xff1E90FF)
		self.toolTipButton.Show()
				
	def OverInButtonSpecial(self, arg):	
		if arg == 0:
			self.toolTipButton.ClearToolTip()
			self.toolTipButton.AppendTextLine("Oddaj przedmioty do zadania")
		elif arg == 1:
			self.toolTipButton.ClearToolTip()
			self.toolTipButton.AppendTextLine("Nagrody za wykonanie wszystkich zadañ", 0xff1E90FF)
			self.toolTipButton.AppendHorizontalLine()
			for i in xrange(len(self.tab_quest_reward)):
				(vnum, count) = self.tab_quest_reward[i]
				self.toolTipButton.AppendTextLine("%s [x%d]" % (str(qu_item.GetItemNameByVnum(vnum)), count))
			if self.type_gui == 1:
				self.toolTipButton.AppendTextLine("Bonus: Si³a Œwiat³a +5%", 0xffFFD700)
			if self.type_gui == 2:
				self.toolTipButton.AppendTextLine("Bonus: Silny przeciwko nawa³nicy +8%", 0xffFFD700)
			if self.type_gui == 3:
				self.toolTipButton.AppendTextLine("Bonus: Silny przeciwko ludziom +2%", 0xffFFD700)
		elif arg == 2:
			self.toolTipButton.ClearToolTip()
			self.toolTipButton.AppendTextLine("Alternatywnie aby ukoñczyæ zadanie oddaj:")
			self.toolTipButton.AppendTextLine("%s [x%d]" % (str(qu_item.GetItemNameByVnum(86797)), GROUP_ITEM_QUEST[self.type_gui]), 0xff1E90FF)
				
		self.toolTipButton.Show()
		
	def OverOutButton(self):
		self.toolTipButton.ClearToolTip()
		self.toolTipButton.Hide()

	def SetInven(self, wndInventory):
		from _weakref import proxy
		self.wndInventory = proxy(wndInventory)
		
	def FireQuestUpdateSend(self, v1, v2, v3, v4, v5, v6, v7, v8, v9, v10):
		self.quest_counter = [v1, v2, v3, v4, v5, v6, v7, v8, v9, v10]
		self.LoadCategory()

	def Open(self, type):
		self.type_gui = int(type)
		if self.type_gui == 3:
			self.UpdateGraphic(1)
		elif self.type_gui == 4:
			self.UpdateGraphic(2)
		elif self.type_gui == 5:
			self.UpdateGraphic(5)
		elif self.type_gui == 6:
			self.UpdateGraphic(6)
		else:
			self.UpdateGraphic(0)
		self.LoadWindow()
		self.SetCenterPosition()
		self.TitleName.SetText(ALL_QUEST_TITLE[self.type_gui])
		self.UpdateTab()
		self.LoadCategory()
		self.FinalRewards.SetText(ALL_QUEST_REWARD[self.type_gui])
		self.Show()
		
	def Close(self):
		if self.toolTipButton:
			self.toolTipButton.Hide()
		self.Hide()

	def OnPressEscapeKey(self):
		self.Close()
		return True
