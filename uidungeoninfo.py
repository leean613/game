import qu_app
import lines as ui
import uiToolTip
import grp
import qu_item
import qu_player
import localeInfo

import uiScriptLocale
import uiCommon
import constInfo
import nonplayer
import renderTarget
import os
import shutil
import qu_net
from datetime import datetime

RENDER_TARGET_INDEX = 1500

BOSS_MODEL = {
0 : [120.0, 1.3, 55],
12302 : [120.0, 1.3, 50],
1093 : [120.0, 1.3, 55],
12314 : [120.0, 1.3, 45],
12324 : [120.0, 1.3, 65],
12334 : [120.0, 1.4, 75],
12343 : [140.0, 1.8, 85],
12353 : [220.0, 1.9, 75],
12364 : [150.0, 1.9, 80],
12373 : [140.0, 1.9, 70],
12384 : [160.0, 1.9, 70],
12395 : [160.0, 1.9, 70],
12403 : [120.0, 1.9, 80],
98000 : [120.0, 1.5, 55],
98001 : [120.0, 1.5, 55],
98002 : [120.0, 1.5, 55],
98003 : [120.0, 1.5, 55],
26557 : [80.0, 1.4, 60],
26582 : [80.0, 1.4, 40],
98005 : [80.0, 1.4, 60],
26586 : [80.0, 1.4, 40],
#light dungeon
28606 : [80.0, 1.5, 55],
28615 : [80.0, 1.5, 90],
28626 : [80.0, 1.5, 90],
98006 : [80.0, 1.4, 55],
98007 : [80.0, 1.4, 90],
98008 : [80.0, 1.4, 90],
# 210 Update Dungeon
13303 : [80.0, 1.4, 70],
13305 : [80.0, 1.4, 70],
97510 : [80.0, 1.4, 70],
13314 : [80.0, 1.4, 83],
13325 : [80.0, 1.4, 87],
13334 : [80.0, 1.9, 69],
13345 : [80.0, 1.4, 87],
97500 : [80.0, 1.6, 70],
97501 : [80.0, 1.4, 83],
97502 : [80.0, 1.5, 87],
97503 : [80.0, 1.4, 69],
97504 : [80.0, 1.9, 87],
#Party Chaos
13410 : [80.0, 1.5, 60],
13610 : [80.0, 1.5, 60],
13417 : [80.0, 1.5, 60],
13418 : [80.0, 1.5, 60],
#SEP UPDATE
15790 : [165.0, 1.5, 65],
14760 : [165.0, 1.5, 65],
15704 : [150.0, 1.5, 65],
15717 : [80.0, 1.8, 85],
#
13421 : [165.0, 1.9, 65],
13422 : [150.0, 1.9, 65],
13423 : [80.0, 1.8, 85],
#Viking Update
15724 : [150.0, 1.8, 65],
15734 : [150.0, 1.8, 65],
15726 : [150.0, 1.8, 65],
15736 : [150.0, 1.4, 65],
#Academy Dungeon
15504 : [150.0, 1.8, 58],
15514 : [150.0, 1.8, 58],
15524 : [150.0, 1.8, 58],
15534 : [150.0, 1.8, 58],
15544 : [150.0, 1.8, 58],
15554 : [150.0, 1.8, 58],
15564 : [150.0, 1.8, 58],
15565 : [150.0, 1.8, 58],
15566 : [150.0, 1.8, 58],
15501 : [80.0, 1.5, 58],
#valhalla
28860 : [80.0, 1.8, 65],
28862 : [80.0, 1.8, 45],
28863 : [80.0, 1.8, 65],
28864 : [80.0, 1.8, 45],
28875 : [80.0, 1.8, 65],
28876 : [80.0, 1.8, 45],
#pve
29607 : [80.0, 1.8, 65],
29617 : [80.0, 1.8, 65],
29627 : [80.0, 1.8, 65],
#Glory 10
29707 : [150.0, 1.9, 55],
#Fires
29714 : [150.0, 1.9, 65],
29725 : [150.0, 1.9, 75],
29734 : [150.0, 1.9, 55],
29744 : [150.0, 1.9, 65],
29753 : [150.0, 1.9, 55],
24657 : [150.0, 1.9, 65],
24658 : [150.0, 1.9, 75],
24659 : [150.0, 1.9, 55],
24660 : [150.0, 1.9, 65],
24661 : [150.0, 1.9, 55],
#asgard
28360 : [80.0, 1.8, 85],
28362 : [80.0, 1.8, 85],
#aaru
26770 : [80.0, 1.8, 85],
26771 : [80.0, 1.8, 85],
#undead party
14462 : [80.0, 1.8, 85],
14404 : [80.0, 1.8, 85],
#ice party
14662 : [80.0, 1.8, 78],
14405 : [80.0, 1.8, 78],
#update 24
47504 : [80.0, 1.8, 70], #150 #1
47505 : [80.0, 1.8, 70], #150 #1
47515 : [80.0, 1.8, 75], #150 #2
47516 : [80.0, 1.8, 75], #150 #2
47524 : [80.0, 1.8, 60], #200 #1
47525 : [80.0, 1.8, 60], #200 #1
47534 : [80.0, 1.8, 60], #200 #2
47535 : [80.0, 1.8, 60], #200 #2
47544 : [80.0, 1.8, 70], #15ch
47555 : [80.0, 1.8, 70], #17ch
47556 : [80.0, 1.8, 70], #17ch
47565 : [80.0, 1.8, 65], #19ch
47566 : [80.0, 1.8, 65], #19ch
#party update 24
47576 : [80.0, 1.8, 65], #150
47577 : [80.0, 1.8, 65], #150
47590 : [80.0, 1.8, 40], #200
47591 : [80.0, 1.8, 40], #200
#EVENT
13658 : [80.0, 1.8, 60], 
13668 : [80.0, 1.8, 60], 
13678 : [80.0, 1.8, 60], 
13688 : [80.0, 1.8, 60], 
13698 : [80.0, 1.8, 60], 
13659 : [80.0, 1.8, 60], 
#EVENT2
36705 : [80.0, 1.8, 65], 
36715 : [80.0, 1.8, 65], 
36725 : [80.0, 1.8, 65], 
36735 : [80.0, 1.8, 65], 
36745 : [80.0, 1.8, 65], 
36755 : [80.0, 1.8, 65], 
36706 : [80.0, 1.8, 65], 
#EVENT_PARTY
14314 : [80.0, 1.8, 75], 
14324 : [80.0, 1.8, 75], 
14334 : [80.0, 1.8, 75], 
14344 : [80.0, 1.8, 75], 
14315 : [80.0, 1.8, 75],
#update25
49504 : [80.0, 1.8, 50], #22
49503 : [80.0, 1.8, 50], #22
49514 : [80.0, 1.8, 60], #22
#party20
49650 : [80.0, 1.9, 65],
49653 : [80.0, 1.9, 65],
#academy3
49804 : [80.0, 1.9, 50],
49805 : [80.0, 1.9, 50],
49814 : [80.0, 1.9, 55],
49815 : [80.0, 1.9, 55],
49824 : [80.0, 1.9, 50],
49825 : [80.0, 1.9, 50],
49834 : [80.0, 1.9, 65],
49835 : [80.0, 1.9, 65],
#academy3party
49904 : [80.0, 1.9, 65],
49923 : [80.0, 1.9, 60],
49942 : [80.0, 1.9, 65],
49964 : [80.0, 1.9, 80],
}

class DungeonInfo(ui.ScriptWindow):
	TOOLTIP_NORMAL_COLOR = grp.GenerateColor(0.9490, 0.9058, 0.7568, 1.0)
	TOOLTIP_SPECIAL_COLOR = grp.GenerateColor(1.0, 0.7843, 0.0, 1.0)
	ITEM_SLOT_ENABLE = "d:/ymir work/ui/pet/skill_button/skill_enable_button.sub"
	MIN_SCROLLBAR_LIST = 6

	def __init__(self):
		ui.ScriptWindow.__init__(self)

		self.dungeonIndex = 0
		self.dungeonButton = {}
		# self.dungeonImage = {}
		# self.dungeonImageIcon = {}
		self.dungeonName = {}
		self.dungeonNameIcon = {}
		# self.dungeonStatus = {}
		self.dungeonItemToolTip = None
		self.toolTipButton2 = None
		self.questionDialog = None
		self.dungeonRankingIndex = None
		self.block_ref = 0
		self.categorytab = {}

		self.isLoaded = False

	def __del__(self):
		ui.ScriptWindow.__del__(self)

		self.dungeonIndex = 0
		self.dungeonButton = {}
		# self.dungeonImage = {}
		# self.dungeonImageIcon = {}
		self.dungeonName = {}
		self.dungeonNameIcon = {}
		# self.dungeonStatus = {}
		self.dungeonItemToolTip = None
		self.toolTipButton2 = None
		self.questionDialog = None
		self.dungeonRankingIndex = None
		self.block_ref = 0
		self.categorytab = {}

		self.isLoaded = False

	def LoadDialog(self):
		try:
			pyScrLoader = ui.PythonScriptLoader()
			pyScrLoader.LoadScriptFile(self, "UIScript/DungeonInfoWindow.py")
		except:
			import exception
			exception.Abort("DungeonInfo.LoadDialog.LoadScript")

		try:
			self.dungeonBoard = self.GetChild("DungeonBoard")
			self.dungeonBoardTitleBar = self.GetChild("DungeonBoardTitleBar")

			self.dungeonButtonBoard = self.GetChild("DungeonButtonBoard")
			#self.dungeonButtonThinBoard = self.GetChild("DungeonButtonThinBoard")
			self.dungeonInfoItemSlot = self.GetChild("DungeonInfoItemSlot")

			self.dungeonScrollBar = self.GetChild("ScrollBar")
			self.dungeonInfoBoard = self.GetChild("DungeonInfoBoard")

			self.dungeonInfoName = self.GetChild("DungeonInfoName")
			self.dungeonInfoLevelLimit = self.GetChild("DungeonInfoLevelLimit")
			self.dungeonInfoBossVnum = self.GetChild("DungeonInfoBossVnum")
			self.dungeonInfoStrengthBonus = self.GetChild("DungeonInfoStrengthBonus")
			self.dungeonInfoResistanceBonus = self.GetChild("DungeonInfoResistanceBonus")
			self.dungeonInfoTotalFinished = self.GetChild("DungeonInfoTotalFinished")
			self.dungeonInfoFastestTime = self.GetChild("DungeonInfoFastestTime")

			self.dungeonInfoTeleportButton = self.GetChild("DungeonInfoTeleportButton")
			self.GoldText = self.GetChild("GoldText")

			self.dungeonRank1Button = self.GetChild("DungeonRank1Button")
			self.dungeonRank2Button = self.GetChild("DungeonRank2Button")
			self.DropInfo = self.GetChild("DropInfo")
			self.DungeonTime = self.GetChild("Dungeon_Time")

		except:
			import exception
			exception.Abort("DungeonInfo.LoadDialog.GetChild")

		self.dungeonBoardTitleBar.SetCloseEvent(ui.__mem_func__(self.Close))
		self.dungeonInfoTeleportButton.SetEvent(self.TeleportDungeon)

		self.dungeonInfoItemSlot.SetOverInItemEvent(ui.__mem_func__(self.OverInItem))
		self.dungeonInfoItemSlot.SetOverOutItemEvent(ui.__mem_func__(self.OverOutItem))

		self.dungeonRank1Button.SetEvent(lambda arg = 1: self.OpenRankingBoard(arg))
		self.dungeonRank2Button.SetEvent(lambda arg = 2: self.OpenRankingBoard(arg))
		self.DropInfo.SetEvent(lambda: self.DropInfoView())

		self.LoadDungeonButtons()

		self.ModelPreview = ui.RenderTarget()
		self.ModelPreview.SetParent(self)
		self.ModelPreview.SetSize(315, 120)
		self.ModelPreview.SetPosition(11, 38)
		self.ModelPreview.SetRenderTarget(RENDER_TARGET_INDEX)
		self.ModelPreview.Show()

		renderTarget.SetBackground(RENDER_TARGET_INDEX, "d:/ymir work/ui/render_target.tga")
		renderTarget.SetVisibility(RENDER_TARGET_INDEX, True)
		renderTarget.SetCameraHeight(RENDER_TARGET_INDEX, 120.0)
		renderTarget.SetCameraPitch(RENDER_TARGET_INDEX, 100.0)
		renderTarget.SetZoom(RENDER_TARGET_INDEX, 1.3)
		renderTarget.SelectModel(RENDER_TARGET_INDEX, constInfo.dungeonInfo[self.dungeonIndex]['bossVnum'])	
		
		self.LoadDungeonInfoBoard(constInfo.SAVE_DUNGEON_CAT)
		
		self.toolTipButton2 = uiToolTip.ToolTipCircle()
		self.toolTipButton2.Hide()
		
		self.DungeonShowAll = ui.Button()
		self.DungeonShowAll.SetParent(self)
		self.DungeonShowAll.SetPosition(20, 0)
		self.DungeonShowAll.SetUpVisual("d:/ymir work/ui/shop_button/history_1.png")
		self.DungeonShowAll.SetOverVisual("d:/ymir work/ui/shop_button/history_2.png")
		self.DungeonShowAll.SetDownVisual("d:/ymir work/ui/shop_button/history_3.png")
		self.DungeonShowAll.SetEvent(ui.__mem_func__(self.DungeonShowAllFunc))
		# self.DungeonShowAll.ShowToolTip = ui.safe_arg_call(self.OverInToolTip, localeInfo.DUNGEON_HIDE_INFO_2)
		# self.DungeonShowAll.HideToolTip = ui.__mem_func__(self.OverOutToolTip)
		self.DungeonShowAll.Show()
		
		self.DungeonShowAll.ShowToolTip = ui.safe_arg_call(self.OverInButtonDesc, 1)
		self.DungeonShowAll.HideToolTip = ui.__mem_func__(self.OverOutButtonDesc)

		self.DungeoUpdateAll = ui.Button()
		self.DungeoUpdateAll.SetParent(self)
		self.DungeoUpdateAll.SetPosition(50, 0)
		self.DungeoUpdateAll.SetUpVisual("d:/ymir work/ui/gui_graphic/new_ui/sort1.png")
		self.DungeoUpdateAll.SetOverVisual("d:/ymir work/ui/gui_graphic/new_ui/sort2.png")
		self.DungeoUpdateAll.SetDownVisual("d:/ymir work/ui/gui_graphic/new_ui/sort3.png")
		self.DungeoUpdateAll.SetEvent(ui.__mem_func__(self.DungeonShowUpdateFunc))
		# self.DungeoUpdateAll.ShowToolTip = ui.safe_arg_call(self.OverInToolTip, localeInfo.DUNGEON_HIDE_INFO_3)
		# self.DungeoUpdateAll.HideToolTip = ui.__mem_func__(self.OverOutToolTip)
		self.DungeoUpdateAll.Show()
		
		self.DungeoUpdateAll.ShowToolTip = ui.safe_arg_call(self.OverInButtonDesc, 2)
		self.DungeoUpdateAll.HideToolTip = ui.__mem_func__(self.OverOutButtonDesc)
		
		self.ReturnDungeonButton = ui.Button()
		self.ReturnDungeonButton.SetParent(self)
		self.ReturnDungeonButton.SetPosition(355, 410)
		self.ReturnDungeonButton.SetUpVisual("d:/ymir work/ui/game/myshop_deco/select_btn_01.sub")
		self.ReturnDungeonButton.SetOverVisual("d:/ymir work/ui/game/myshop_deco/select_btn_02.sub")
		self.ReturnDungeonButton.SetDownVisual("d:/ymir work/ui/game/myshop_deco/select_btn_03.sub")
		self.ReturnDungeonButton.SetText("|cffeccf98Powrót na Wyprawê|h|r")
		self.ReturnDungeonButton.SetEvent(ui.__mem_func__(self.DungeonReturned))
		self.ReturnDungeonButton.ShowToolTip = ui.safe_arg_call(self.OverInButtonReturn)
		self.ReturnDungeonButton.HideToolTip = ui.__mem_func__(self.OverOutButtonReturn)
		self.ReturnDungeonButton.Show()
		
		self.toolTipButtonReturn = uiToolTip.ToolTip()
		self.toolTipButtonReturn.Hide()
		
		self.toolTipButtonDesc = uiToolTip.ToolTip()
		self.toolTipButtonDesc.Hide()
		
		self.toolTipButtonTime = uiToolTip.ToolTip()
		self.toolTipButtonTime.Hide()

		self.isLoaded = True
		
		category_name = ["Wyprawy solo", "Wyprawy grupowe"] 
		position = [35, 195] 
		for i in xrange(2):
			self.categorytab[i] = ui.MakeRadioButton2(self, position[i], 410, "|cffeccf98" + category_name[i] + "|h|r", "d:/ymir work/ui/game/myshop_deco/", "select_btn_01.sub", "select_btn_02.sub", "select_btn_03.sub")
			self.categorytab[i].SetEvent(lambda arg=i, arg2 = 0: self.OnClickCategory(arg, arg2))
			self.categorytab[i].Show()
			
	def DungeonReturned(self):
		qu_net.GetPetLevelWithServer("/dungeon_return")
		
	def OverInButtonReturn(self):
		self.toolTipButtonReturn.ClearToolTip()
		self.toolTipButtonReturn.AppendSpace2(120)
		self.toolTipButtonReturn.AppendTextLine("Powrót na Wyprawê", 0xff56989e)
		self.toolTipButtonReturn.AppendTextLine("Aby wróciæ na wyprawê musisz:")
		self.toolTipButtonReturn.AppendTextLine("Znajdowaæ siê na tym samym kanale co wyprawa", 0xFFeccf98)
		self.toolTipButtonReturn.AppendTextLine("Wróæiæ w czasie maksymalnie 5 minut", 0xFFeccf98)
		self.toolTipButtonReturn.AppendTextLine("")
		self.toolTipButtonReturn.AppendTextLine("Jeœli nic siê nie wydarzy po klikniêciu to znaczy")
		self.toolTipButtonReturn.AppendTextLine("ze wyprawa siê zakoñczy³a lub znajdujesz siê")
		self.toolTipButtonReturn.AppendTextLine("na innym kanale ni¿ rozpoczyna³eœ wyprawê")
		self.toolTipButtonReturn.AppendTextLine("")
		self.toolTipButtonReturn.AppendTextLine("Powrót jest na wyprawy SOLO", 0xFFeccf98)
		self.toolTipButtonReturn.AppendTextLine("Na grupowe znajduje siê u NPC od wyprawy", 0xFFeccf98)
		self.toolTipButtonReturn.Show()
	
	def OverOutButtonReturn(self):
		self.toolTipButtonReturn.ClearToolTip()
		self.toolTipButtonReturn.Hide()
		
	def OverInButtonDesc(self, type):
		self.toolTipButtonDesc.ClearToolTip()
		if type == 1:
			self.toolTipButtonDesc.AppendTextLine(localeInfo.DUNGEON_HIDE_INFO_2)
		elif type == 2:
			self.toolTipButtonDesc.AppendTextLine(localeInfo.DUNGEON_HIDE_INFO_3)
		elif type == 3:
			self.toolTipButtonDesc.AppendTextLine(localeInfo.DUNGEON_HIDE_INFO_1)
		self.toolTipButtonDesc.Show()
	
	def OverOutButtonDesc(self):
		self.toolTipButtonDesc.ClearToolTip()
		self.toolTipButtonDesc.Hide()
		
	def OverInButtonTime(self, text):
		self.toolTipButtonTime.ClearToolTip()
		self.toolTipButtonTime.AppendTextLine(text)
		self.toolTipButtonTime.Show()
	
	def OverOutButtonTime(self):
		self.toolTipButtonTime.ClearToolTip()
		self.toolTipButtonTime.Hide()

	def OnClickCategory(self, arg, type):
		for i in self.categorytab:
			self.categorytab[i].SetUp()
		self.categorytab[arg].Down()
		
		if arg == 0:
			if os.path.exists("settings/dungeon_hide/"+str(qu_player.GetName())+"/group"):
				os.remove("settings/dungeon_hide/"+str(qu_player.GetName())+"/group")
		else:
			if not os.path.exists("settings/dungeon_hide/"+str(qu_player.GetName())+"/"):
				os.makedirs("settings/dungeon_hide/"+str(qu_player.GetName())+"/")
			load_affect = "settings/dungeon_hide/"+str(qu_player.GetName())+"/group"
			f = open(load_affect, "w")
			f.write("1")
			f.close()
		if type == 0:
			self.DungeonShowUpdateFunc()
		
	def DungeonShowAllFunc(self):
		self.block_ref = qu_app.GetGlobalTime()+2000
		if os.path.exists("settings/dungeon_hide/"+str(qu_player.GetName())+"/"):
			shutil.rmtree("settings/dungeon_hide/"+str(qu_player.GetName())+"/")
		os.makedirs("settings/dungeon_hide/"+str(qu_player.GetName())+"/")
		
		self.dungeonIndex = 0
		
		constInfo.dungeonInfo = []
		self.dungeonButton = {}
		self.dungeonName = {}
		self.dungeonNameIcon = {}
		import event
		event.QuestButtonClick(constInfo.load_dungeon_index)

	def DungeonShowUpdateFunc(self):
		self.block_ref = qu_app.GetGlobalTime()+2000
		self.dungeonIndex = 0
		constInfo.dungeonInfo = []
		self.dungeonButton = {}
		self.dungeonName = {}
		self.dungeonNameIcon = {}
		import event
		event.QuestButtonClick(constInfo.load_dungeon_index)

	def Close(self):
		if self.toolTipButton2:
			self.toolTipButton2.Hide()
		if self.dungeonItemToolTip:
			self.dungeonItemToolTip.HideToolTip()

		self.isLoaded = False
		self.Hide()

	def OnPressEscapeKey(self):
		self.Close()
		return True

	def Open(self):
		if not self.isLoaded:
			self.LoadDialog()

		self.SetCenterPosition()
		self.SetTop()
		if os.path.exists("settings/dungeon_hide/"+str(qu_player.GetName())+"/group"):
			self.OnClickCategory(1, 1)
		else:
			self.OnClickCategory(0, 1)
		self.Show()

	def LoadDungeonButtons(self):
		if not constInfo.dungeonInfo:
			return

		for index in xrange(min(self.MIN_SCROLLBAR_LIST, len(constInfo.dungeonInfo))):
			self.AppendDungeonButton(
				index,\
				self.dungeonButtonBoard,\
				6, 5 + (38 * index)
			)

		if len(constInfo.dungeonInfo) <= self.MIN_SCROLLBAR_LIST:
			# self.dungeonScrollBar.SetMiddleBarSize(float(len(constInfo.dungeonInfo)) / float(len(constInfo.dungeonInfo)))
			self.dungeonScrollBar.Show()
		else:
			# self.dungeonScrollBar.SetMiddleBarSize(float(self.MIN_SCROLLBAR_LIST) / float(len(constInfo.dungeonInfo)))
			self.dungeonScrollBar.Show()

		self.dungeonScrollBar.SetScrollEvent(self.OnScroll)

	def OnScroll(self):
		button_count = len(self.dungeonButton)
		pos = int(self.dungeonScrollBar.GetPos() * (len(constInfo.dungeonInfo) - button_count))

		self.dungeonButton = {}
		self.dungeonName = {}
		self.dungeonNameIcon = {}

		for idx in xrange(min(self.MIN_SCROLLBAR_LIST, button_count)):
			realPos = idx + pos

			self.AppendDungeonButton(
				realPos,\
				self.dungeonButtonBoard,\
				6, 5 + (38 * idx)
			)

			if realPos != self.dungeonIndex:
				dungeon_button = "d:/ymir work/ui/gui_graphic/dungeon_gui/dungeon_slot1"
				if qu_player.SetMountLevel(qu_player.LEVEL) < int(constInfo.dungeonInfo[realPos]['level_limit']) or qu_player.SetMountLevel(qu_player.LEVEL) > int(constInfo.dungeonInfo[realPos]['max_level_limit']):
					dungeon_button = "d:/ymir work/ui/gui_graphic/dungeon_gui/dungeon_slot2"
				if int(constInfo.dungeonInfo[realPos]['max_glory']) != 0:
					if qu_player.SetMountLevel(qu_player.GLORY_LEVEL) < int(constInfo.dungeonInfo[realPos]['glory_limit']) or qu_player.SetMountLevel(qu_player.GLORY_LEVEL) > int(constInfo.dungeonInfo[realPos]['max_glory']):
						dungeon_button = "d:/ymir work/ui/gui_graphic/dungeon_gui/dungeon_slot2"
				self.dungeonButton[realPos].SetUpVisual(dungeon_button + ".png")
				self.dungeonButton[realPos].SetOverVisual(dungeon_button + "_2.png")
				self.dungeonButton[realPos].SetDownVisual(dungeon_button + "_3.png")

	def OnMouseWheel(self, nLen):
		if nLen > 0:
			self.dungeonScrollBar.OnUp()
		else:
			self.dungeonScrollBar.OnDown()
		return True
		
	def GetBonusPosition(self, name):
		if name == localeInfo.DUNGEON_GUI_INFO_1:
			return 88
		elif name == localeInfo.DUNGEON_GUI_INFO_2:
			return 80
		elif name == localeInfo.DUNGEON_GUI_INFO_3:
			return 86
		elif name == localeInfo.DUNGEON_GUI_INFO_4:
			return 86
		elif name == localeInfo.DUNGEON_GUI_INFO_5:
			return 80
		elif name == localeInfo.DUNGEON_GUI_INFO_6:
			return 86
		elif name == localeInfo.DUNGEON_GUI_INFO_7:
			return 83
		elif name == localeInfo.DUNGEON_GUI_INFO_8:
			return 80
		elif name == localeInfo.DUNGEON_GUI_INFO_9:
			return 88
		elif name == localeInfo.DUNGEON_GUI_INFO_10:
			return 92
		elif name == localeInfo.DUNGEON_GUI_INFO_11:
			return 82
		elif name == localeInfo.DUNGEON_GUI_INFO_12:
			return 88
		elif name == localeInfo.DUNGEON_GUI_INFO_13:
			return 80
		elif name == localeInfo.DUNGEON_GUI_INFO_LIGHT:
			return 84
		elif name == localeInfo.DUNGEON_GUI_INFO_VIKING:
			return 80
		elif name == localeInfo.DUNGEON_GUI_INFO_ASGARD:
			return 65
		elif name == localeInfo.DUNGEON_GUI_INFO_EVENT:
			return 80
		elif name == localeInfo.DUNGEON_GUI_INFO_20:
			return 65

	def AppendDungeonButton(self, index, parent, x, y):
		self.dungeonButton[index] = ui.Button()
		self.dungeonButton[index].SetParent(parent)
		dungeon_button = "d:/ymir work/ui/gui_graphic/dungeon_gui/dungeon_slot1"
		if qu_player.SetMountLevel(qu_player.LEVEL) < int(constInfo.dungeonInfo[index]['level_limit']) or qu_player.SetMountLevel(qu_player.LEVEL) > int(constInfo.dungeonInfo[index]['max_level_limit']):
			dungeon_button = "d:/ymir work/ui/gui_graphic/dungeon_gui/dungeon_slot2"
		if int(constInfo.dungeonInfo[index]['max_glory']) != 0:
			if qu_player.SetMountLevel(qu_player.GLORY_LEVEL) < int(constInfo.dungeonInfo[index]['glory_limit']) or qu_player.SetMountLevel(qu_player.GLORY_LEVEL) > int(constInfo.dungeonInfo[index]['max_glory']):
				dungeon_button = "d:/ymir work/ui/gui_graphic/dungeon_gui/dungeon_slot2"
		
		self.dungeonButton[index].SetUpVisual(dungeon_button + ".png")
		self.dungeonButton[index].SetOverVisual(dungeon_button + "_2.png")
		self.dungeonButton[index].SetDownVisual(dungeon_button + "_3.png")
		self.dungeonButton[index].SetPosition(x, y)
		self.dungeonButton[index].SetEvent(lambda: self.LoadDungeonInfoBoard(index))
		self.dungeonButton[index].Show()

		dungeonMapIndex = constInfo.dungeonInfo[index]['map_index']
		dungeonMapName = constInfo.MapNameByIndex(dungeonMapIndex)

		self.dungeonName[index] = ui.TextLine()
		self.dungeonName[index].SetParent(self.dungeonButton[index])
		self.dungeonName[index].SetPosition(40, 10)
		self.dungeonName[index].SetText("%s" % dungeonMapName)
		self.dungeonName[index].Show()
		
		self.dungeonNameIcon[index] = ui.Button()
		self.dungeonNameIcon[index].SetParent(self.dungeonButton[index])
		self.dungeonNameIcon[index].SetPosition(180, 3)
		self.dungeonNameIcon[index].SetUpVisual("d:/ymir work/ui/dungeon_icon1.png")
		self.dungeonNameIcon[index].SetOverVisual("d:/ymir work/ui/dungeon_icon2.png")
		self.dungeonNameIcon[index].SetDownVisual("d:/ymir work/ui/dungeon_icon3.png")
		self.dungeonNameIcon[index].SetEvent(ui.__mem_func__(self.DungeonHideButton), constInfo.dungeonInfo[index]['map_index'])
		# self.dungeonNameIcon[index].ShowToolTip = ui.safe_arg_call(self.OverInToolTip, localeInfo.DUNGEON_HIDE_INFO_1)
		# self.dungeonNameIcon[index].HideToolTip = ui.__mem_func__(self.OverOutToolTip)
		self.dungeonNameIcon[index].Show()
		
		self.dungeonNameIcon[index].ShowToolTip = ui.safe_arg_call(self.OverInButtonDesc, 3)
		self.dungeonNameIcon[index].HideToolTip = ui.__mem_func__(self.OverOutButtonDesc)

	def OverInToolTip(self, text):
		self.toolTipButton2.ClearToolTip()
		# self.toolTipButton2.AppendTextLine(localeInfo.DUNGEON_HIDE_INFO_1)
		self.toolTipButton2.AppendTextLine(text)
		self.toolTipButton2.Show()
		
	def OverOutToolTip(self) :
		self.toolTipButton2.Hide()
		
	def DungeonHideButton(self, index):
		self.block_ref = qu_app.GetGlobalTime()+2000
		if not os.path.exists("settings/dungeon_hide/"+str(qu_player.GetName())+"/"):
			os.makedirs("settings/dungeon_hide/"+str(qu_player.GetName())+"/")
		self.toolTipButton2.Hide()
		load_affect = "settings/dungeon_hide/"+str(qu_player.GetName())+"/dungeon_%d" % (int(index))
		f = open(load_affect, "w")
		f.write("1")
		f.close()
		
		self.dungeonIndex = 0

		self.dungeonButton = {}
		self.dungeonName = {}
		self.dungeonNameIcon = {}
		constInfo.dungeonInfo = []
		import event
		event.QuestButtonClick(constInfo.load_dungeon_index)
		

	def FormatWaitTime(self, time):
		m, s = divmod(time, 60)
		h, m = divmod(m, 60)
		return localeInfo.CLEAR_TIME + " : " + "%1d:%02d:%02d" % (h, m, s)

	def LoadDungeonInfoBoard(self, index):
		constInfo.SAVE_DUNGEON_CAT = int(index)
		self.dungeonRank1Button.Show()
		self.dungeonRank2Button.Show()
		self.dungeonIndex = index
		dungeonInfo = constInfo.dungeonInfo

		if index not in self.dungeonButton:
			return

		dungeon_button = "d:/ymir work/ui/gui_graphic/dungeon_gui/dungeon_slot1"
		if qu_player.SetMountLevel(qu_player.LEVEL) < int(constInfo.dungeonInfo[self.dungeonIndex]['level_limit']) or qu_player.SetMountLevel(qu_player.LEVEL) > int(constInfo.dungeonInfo[self.dungeonIndex]['max_level_limit']):
			dungeon_button = "d:/ymir work/ui/gui_graphic/dungeon_gui/dungeon_slot2"
		if int(constInfo.dungeonInfo[index]['max_glory']) != 0:
			if qu_player.SetMountLevel(qu_player.GLORY_LEVEL) < int(constInfo.dungeonInfo[index]['glory_limit']) or qu_player.SetMountLevel(qu_player.GLORY_LEVEL) > int(constInfo.dungeonInfo[index]['max_glory']):
				dungeon_button = "d:/ymir work/ui/gui_graphic/dungeon_gui/dungeon_slot2"
	
		self.dungeonButton[self.dungeonIndex].SetUpVisual(dungeon_button + ".png")
		self.dungeonButton[self.dungeonIndex].SetOverVisual(dungeon_button + "_2.png")
		self.dungeonButton[self.dungeonIndex].SetDownVisual(dungeon_button + "_3.png")

		pos = int(self.dungeonScrollBar.GetPos() * (len(dungeonInfo) - len(self.dungeonButton)))
		for idx in xrange(len(self.dungeonButton)):
			realPos = idx + pos
			if realPos != self.dungeonIndex:
				dungeon_button2 = "d:/ymir work/ui/gui_graphic/dungeon_gui/dungeon_slot1"
				if qu_player.SetMountLevel(qu_player.LEVEL) < int(constInfo.dungeonInfo[realPos]['level_limit']) or qu_player.SetMountLevel(qu_player.LEVEL) > int(constInfo.dungeonInfo[realPos]['max_level_limit']):
					dungeon_button2 = "d:/ymir work/ui/gui_graphic/dungeon_gui/dungeon_slot2"
				if int(constInfo.dungeonInfo[index]['max_glory']) != 0:
					if qu_player.SetMountLevel(qu_player.GLORY_LEVEL) < int(constInfo.dungeonInfo[index]['glory_limit']) or qu_player.SetMountLevel(qu_player.GLORY_LEVEL) > int(constInfo.dungeonInfo[index]['max_glory']):
						dungeon_button2 = "d:/ymir work/ui/gui_graphic/dungeon_gui/dungeon_slot2"
				# self.dungeonButton[realPos].SetUpVisual(dungeon_button2 + ".png")
				# self.dungeonButton[realPos].SetDownVisual(dungeon_button2 + "_2.png")
				# self.dungeonButton[realPos].SetOverVisual(dungeon_button2 + "_2.png")

		dungeonLevelMinLimit = dungeonInfo[self.dungeonIndex]['level_limit']
		dungeonLevelMaxLimit = dungeonInfo[self.dungeonIndex]['max_level_limit']
		dungeonMapIndex = dungeonInfo[self.dungeonIndex]['map_index']
		dungeonStrengthBonus = str(dungeonInfo[self.dungeonIndex]['strength_bonus'])
		dungeonResistanceBonus = str(dungeonInfo[self.dungeonIndex]['resistance_bonus'])
		dungeonItemVnum = dungeonInfo[self.dungeonIndex]['required_item'][0]
		dungeonItemCount = dungeonInfo[self.dungeonIndex]['required_item'][1]
		dungeonFinished = dungeonInfo[self.dungeonIndex]['finished']
		dungeonFastestTime = dungeonInfo[self.dungeonIndex]['fastest_time']
		dungeonBoss = dungeonInfo[self.dungeonIndex]['bossVnum']
		dungeonJoinTime = dungeonInfo[self.dungeonIndex]['dungeon_check_time']
		gloryLevelLimit = dungeonInfo[self.dungeonIndex]['glory_limit']
		gloryMaxLevelLimit = dungeonInfo[self.dungeonIndex]['max_glory']
		gold_counter = dungeonInfo[self.dungeonIndex]['gold_count']
		
		if gold_counter == 0:
			self.GoldText.Hide()
		else:
			self.GoldText.Show()
			self.GoldText.SetText("Wymagana iloœæ Yang: %s" % (localeInfo.NumberToMoneyStringUnit(gold_counter)))

		dungeonMapName = constInfo.MapNameByIndex(dungeonMapIndex)

		self.dungeonInfoName.SetText("%s" % dungeonMapName)
		if gloryLevelLimit == 0:
			if dungeonLevelMaxLimit == 210:
				self.dungeonInfoLevelLimit.SetText("%d" % (dungeonLevelMinLimit))
				self.dungeonInfoLevelLimit.SetPosition(90, 48)
			else:
				if dungeonLevelMaxLimit == 211:
					dungeonLevelMaxLimit = 210
				if gloryMaxLevelLimit != 0:
					self.dungeonInfoLevelLimit.SetText(localeInfo.DUNGEON_GLORY_LIMIT_2_3 % (dungeonLevelMinLimit, dungeonLevelMaxLimit, gloryMaxLevelLimit))
					self.dungeonInfoLevelLimit.SetPosition(60, 48)
				else:
					self.dungeonInfoLevelLimit.SetText("%d - %d" % (dungeonLevelMinLimit, dungeonLevelMaxLimit))
					self.dungeonInfoLevelLimit.SetPosition(80, 48)
		else:
			if gloryMaxLevelLimit == 0:
				if dungeonLevelMaxLimit == 210:
					self.dungeonInfoLevelLimit.SetText(localeInfo.DUNGEON_GLORY_LIMIT_1 % (dungeonLevelMinLimit, gloryLevelLimit))
					self.dungeonInfoLevelLimit.SetPosition(55, 48)
				else:
					self.dungeonInfoLevelLimit.SetText(localeInfo.DUNGEON_GLORY_LIMIT_2 % (dungeonLevelMinLimit, dungeonLevelMaxLimit, gloryLevelLimit))
					self.dungeonInfoLevelLimit.SetPosition(45, 48)
			else:
				if dungeonLevelMaxLimit == 210:
					if dungeonLevelMinLimit == 210:
						self.dungeonInfoLevelLimit.SetText(localeInfo.DUNGEON_GLORY_LIMIT_2_4 % (dungeonLevelMinLimit, dungeonLevelMinLimit, gloryLevelLimit, gloryMaxLevelLimit))
						self.dungeonInfoLevelLimit.SetPosition(55, 48)
					else:
						self.dungeonInfoLevelLimit.SetText(localeInfo.DUNGEON_GLORY_LIMIT_1_2 % (dungeonLevelMinLimit, gloryLevelLimit, gloryMaxLevelLimit))
						self.dungeonInfoLevelLimit.SetPosition(55, 48)
				else:
					self.dungeonInfoLevelLimit.SetText(localeInfo.DUNGEON_GLORY_LIMIT_2_2 % (dungeonLevelMinLimit, dungeonLevelMaxLimit, gloryLevelLimit, gloryMaxLevelLimit))
					self.dungeonInfoLevelLimit.SetPosition(45, 48)
		if dungeonBoss == 29753:
			self.dungeonInfoBossVnum.SetText("%s" % (nonplayer.GetMonsterName(29755)))
		else:
			self.dungeonInfoBossVnum.SetText("%s" % (nonplayer.GetMonsterName(dungeonBoss)))
		self.dungeonInfoBossVnum.SetPosition(BOSS_MODEL[dungeonBoss][2], 81)
		self.dungeonInfoStrengthBonus.SetText("%s" % (dungeonStrengthBonus))
		self.dungeonInfoResistanceBonus.SetText("%s" % (dungeonResistanceBonus))
		att_pos = self.GetBonusPosition(str(dungeonStrengthBonus))
		abs_pos = self.GetBonusPosition(str(dungeonResistanceBonus))
		self.dungeonInfoStrengthBonus.SetPosition(att_pos, 118)
		self.dungeonInfoResistanceBonus.SetPosition(abs_pos, 155)
		self.dungeonInfoTotalFinished.SetText("|cff56989e%s|h|r %d" % (uiScriptLocale.DUNGEON_INFO_TOTAL_FINISHED, dungeonFinished))
		self.dungeonInfoFastestTime.SetText("|cff56989e%s|h|r %s" % (uiScriptLocale.DUNGEON_INFO_FASTEST_TIME, self.FormatTime(dungeonFastestTime)))

		dungeon_boss_map = {
			12364: 98000, 12373: 98001, 12384: 98002, 12395: 98003, 26557: 98005,
			26582: 26586, 28606: 98006, 28615: 98007, 28626: 98008,
			15724: 15726, 15734: 15736, 28860: 28863, 28862: 28864, 28875: 28876,
			13303: 97500, 13305: 97510, 13314: 97501, 13325: 97502, 13334: 97503,
			13345: 97504, 13410: 13417, 13610: 13418,
			15790: 13421, 15704: 13422, 15717: 13423,
			29714: 24657, 29725: 24658, 29734: 24659, 29744: 24660, 28360: 28362,
			26770: 26771, 14462: 14404, 14662: 14405, 47504: 47505, 47515: 47516,
			47524: 47525, 47534: 47535, 47555: 47556, 47565: 47566, 47576: 47577,
			47590: 47591, 13658: 13659, 13668: 13659, 13678: 13659,
			13688: 13659, 13698: 13659, 14314: 14315, 14324: 14315, 14334: 14315, 14344: 14315, 49504: 49503, 49650: 49653, 49804: 49805, 49814: 49815, 49824: 49825, 49834: 49835,
			36705: 36706, 36715: 36706, 36725: 36706, 36735: 36706, 36745: 36706
		}

		if dungeonBoss in dungeon_boss_map:
			dungeonBoss = dungeon_boss_map[dungeonBoss]

		# if 15504 <= dungeonBoss <= 15564:
			# dungeonBoss = 15501

		renderTarget.SetCameraHeight(RENDER_TARGET_INDEX, BOSS_MODEL[dungeonBoss][0])
		renderTarget.SetCameraPitch(RENDER_TARGET_INDEX, 100.0)
		renderTarget.SetZoom(RENDER_TARGET_INDEX, BOSS_MODEL[dungeonBoss][1])
		renderTarget.SelectModel(RENDER_TARGET_INDEX, dungeonBoss)	
		
		if self.DungeonTime:
			self.DungeonTime.Hide()

		if dungeonItemVnum > 0:
			self.SetItemSlot(dungeonItemVnum, dungeonItemCount)
		else:
			self.SetItemSlot(0, 0)
			self.dungeonInfoItemSlot.SetCoverButton(0, self.ITEM_SLOT_ENABLE, self.ITEM_SLOT_ENABLE, self.ITEM_SLOT_ENABLE, self.ITEM_SLOT_ENABLE, False, False)
			self.dungeonInfoItemSlot.SetAlwaysRenderCoverButton(0)
			
	def DungeonTimmer(self, time):
		left = time - qu_app.GetGlobalTimeStamp()
		if left < 0:
			left = 0 
		if self.DungeonTime:
			# self.DungeonTime.ShowToolTip = ui.safe_arg_call(self.OverInToolTip, localeInfo.DungeonTimes(left))
			# self.DungeonTime.HideToolTip = ui.__mem_func__(self.OverOutToolTip)
			if int(constInfo.dungeonInfo[self.dungeonIndex]['map_index']) == 532:
				self.DungeonTime.ShowToolTip = ui.safe_arg_call(self.OverInButtonTime, localeInfo.DungeonTimes2(left))
			else:
				self.DungeonTime.ShowToolTip = ui.safe_arg_call(self.OverInButtonTime, localeInfo.DungeonTimes(left))
			self.DungeonTime.HideToolTip = ui.__mem_func__(self.OverOutButtonTime)
		
	def OnLoop(self):
		if self.block_ref != 0:
			if self.block_ref > qu_app.GetGlobalTime():
				return
		if not constInfo.dungeonInfo:
			return
		if int(constInfo.dungeonInfo[self.dungeonIndex]['dungeon_check_time']) != 0:
			if qu_app.GetGlobalTimeStamp() < int(constInfo.dungeonInfo[self.dungeonIndex]['dungeon_check_time']):
				if self.DungeonTime:
					if not self.DungeonTime.IsShow():
						self.DungeonTime.Show()
					self.DungeonTimmer(int(constInfo.dungeonInfo[self.dungeonIndex]['dungeon_check_time']))

	def SetItemSlot(self, itemVnum, itemCount):
		itemIndex = itemVnum
		itemCount = itemCount

		self.dungeonInfoItemSlot.SetItemSlot(0, itemIndex, itemCount)
		qu_item.LoadShining(itemVnum)

		self.dungeonItemToolTip = uiToolTip.ItemToolTip()
		self.dungeonItemToolTip.AppendTextLine(qu_item.GetItemName(), self.TOOLTIP_SPECIAL_COLOR)
		self.dungeonItemToolTip.AppendDescription(qu_item.GetItemDescription(), 26)
		self.dungeonItemToolTip.AlignHorizonalCenter()

	def FormatTime(self, seconds):
		if seconds == 0:
			return localeInfo.DUNGEON_INFO_NONE

		m, s = divmod(seconds, 60)
		h, m = divmod(m, 60)

		return "%d:%02d:%02d" % (h, m, s)

	def OverInItem(self):
		if 0 != self.dungeonItemToolTip:
			self.dungeonItemToolTip.ShowToolTip()

	def OverOutItem(self):
		if 0 != self.dungeonItemToolTip:
			self.dungeonItemToolTip.HideToolTip()

	def TeleportDungeon(self):
		mapIndex = constInfo.dungeonInfo[self.dungeonIndex]['map_index']
		gold_counter = constInfo.dungeonInfo[self.dungeonIndex]['gold_count']
		mapName = constInfo.MapNameByIndex(mapIndex)

		if gold_counter == 0:
			self.questionDialog = uiCommon.QuestionDialogWithTimeLimit()
			self.questionDialog.Open(localeInfo.DUNGEON_INFO_DO_YOU_TELEPORT % mapName, 5)
			self.questionDialog.SetAcceptText("")
			self.questionDialog.SetCancelText("")
			self.questionDialog.SetAcceptEvent(lambda arg = True, arg2 = mapIndex, arg3 = gold_counter: self.AnswerTeleport(arg, arg2, arg3))
			self.questionDialog.SetCancelEvent(lambda arg = False, arg2 = 0, arg3 = 0: self.AnswerTeleport(arg, arg2, arg3))
			self.questionDialog.SetCancelOnTimeOver()
			self.questionDialog.SetTop()
		else:
			self.questionDialog = uiCommon.QuestionDialogWithTimeLimit()
			self.questionDialog.Open(localeInfo.DUNGEON_INFO_DO_YOU_TELEPORT2 % mapName, 5)
			self.questionDialog.SetAcceptText("")
			self.questionDialog.SetCancelText("")
			self.questionDialog.SetAcceptEvent(lambda arg = True, arg2 = mapIndex, arg3 = gold_counter: self.AnswerTeleport(arg, arg2, arg3))
			self.questionDialog.SetCancelEvent(lambda arg = False, arg2 = 0, arg3 = 0: self.AnswerTeleport(arg, arg2, arg3))
			self.questionDialog.SetCancelOnTimeOver()
			self.questionDialog.SetTop()

	def AnswerTeleport(self, answer, index, check_dung):
		if not self.questionDialog:
			return

		if answer == True:
			if check_dung == 0:
				import event

				dungeonMapCoords = constInfo.dungeonInfo[self.dungeonIndex]['map_coords']
				x, y = int(dungeonMapCoords[0]), int(dungeonMapCoords[1])

				constInfo.dungeonData["quest_cmd"] = "WARP#%d#%d" % (x, y)
				event.QuestButtonClick(int(constInfo.dungeonData["quest_index"]))
			else:
				qu_net.GetPetLevelWithServer("/dungeon_start %d" % index)

		self.questionDialog.Close()
		self.questionDialog = None

	def OpenRankingBoard(self, rankType):
		if rankType > 0:
			mapIndex = constInfo.dungeonInfo[self.dungeonIndex]['map_index']

			import event
			constInfo.dungeonData["quest_cmd"] = "RANKING#%d#%d" % (mapIndex, rankType)
			constInfo.dungeonRanking["ranking_type"] = rankType
			event.QuestButtonClick(int(constInfo.dungeonData["quest_index"]))
			
	def DropInfoView(self):
		if constInfo.dungeonInfo[self.dungeonIndex]['bossVnum'] == 29753:
			self.interface.ToggleOpenMobDrop(29755)
		else:
			self.interface.ToggleOpenMobDrop(constInfo.dungeonInfo[self.dungeonIndex]['bossVnum'])

	def BindInterfaceClass(self, interface):
		self.interface = interface

class DungeonRank(ui.ScriptWindow):
	SLOT_RANKING = 0
	SLOT_PLAYER_NAME = 1
	SLOT_PLAYER_LEVEL = 2
	SLOT_POINT_TYPE = 3

	MAX_LINE_COUNT = 5

	def __init__(self):
		ui.ScriptWindow.__init__(self)

		self.NowStartLineNumber = 0
		self.dungeonRankingScrollBar = None
		self.ResultButtonList = []
		self.ResultSlotList = {}
		self.MyResultSlotList = []

		self.isLoaded = False

	def __del__(self):
		ui.ScriptWindow.__del__(self)

		self.NowStartLineNumber = 0
		self.dungeonRankingScrollBar = None
		self.ResultButtonList = []
		self.ResultSlotList = {}
		self.MyResultSlotList = []

		self.isLoaded = False

	def LoadDialog(self):
		try:
			pyScrLoader = ui.PythonScriptLoader()
			pyScrLoader.LoadScriptFile(self, "UIScript/DungeonRankingWindow.py")
		except:
			import exception
			exception.Abort("DungeonRank.LoadDialog.LoadScript")

		try:
			self.dungeonRankingTitleBar = self.GetChild("DungeonRankingTitleBar")
			self.dungeonRankingTitleName = self.GetChild("DungeonRankingTitleName")
			self.dungeonRankingScrollBar = self.GetChild("DungeonRankingScrollBar")

			self.dungeonRankingResultPosition = self.GetChild("ResultRanking")
			self.dungeonRankingResultName = self.GetChild("ResultName")
			self.dungeonRankingResultLevel = self.GetChild("ResultLevel")
			self.dungeonRankingResultPoints = self.GetChild("ResultPoints")

		except:
			import exception
			exception.Abort("DungeonRank.__LoadWindow.SetObject")

		self.dungeonRankingTitleBar.SetCloseEvent(ui.__mem_func__(self.Close))
		self.dungeonRankingScrollBar.SetScrollEvent(ui.__mem_func__(self.OnScrollControl))

		self.MakeUiBoard()
		self.RefreshDungeonRanking()

		self.isLoaded = True

	def MakeUiBoard(self):
		try:
			yPos = 0
			for i in range(0, self.MAX_LINE_COUNT+1):
				yPos = 65 + i * 24
				if i == 5:
					yPos += 10

				## ¼øÀ§
				RankingSlotImage = ui.MakeImageBox(self, "d:/ymir work/ui/public/parameter_slot_00.sub", 23, yPos)
				RankingSlotImage.SetAlpha(0)
				RankingSlot = ui.MakeTextLine(RankingSlotImage)
				self.Children.append(RankingSlotImage)
				self.Children.append(RankingSlot)

				## ±æµå¸í
				GuildNameImage = ui.MakeImageBox(self, "d:/ymir work/ui/public/parameter_slot_04.sub", 77, yPos)
				GuildNameImage.SetAlpha(0)
				GuildNameSlot = ui.MakeTextLine(GuildNameImage)
				self.Children.append(GuildNameImage)
				self.Children.append(GuildNameSlot)

				## Âü¿©ÀÎ¿ø
				MemberCountSlotImage = ui.MakeImageBox(self, "d:/ymir work/ui/public/parameter_slot_00.sub", 205, yPos)
				MemberCountSlotImage.SetAlpha(0)
				MemberCountSlot = ui.MakeTextLine(MemberCountSlotImage)
				self.Children.append(MemberCountSlotImage)
				self.Children.append(MemberCountSlot)

				## Å¬¸®¾î ½Ã°£
				ClearTimeSlotImage = ui.MakeImageBox(self, "d:/ymir work/ui/public/parameter_slot_00.sub", 270, yPos)
				ClearTimeSlotImage.SetAlpha(0)
				ClearTimeSlot = ui.MakeTextLine(ClearTimeSlotImage)
				self.Children.append(ClearTimeSlotImage)
				self.Children.append(ClearTimeSlot)

				if i < self.MAX_LINE_COUNT:
					tempguildlankingslotlist = []
					tempguildlankingslotlist.append(RankingSlot)

					tempguildlankingslotlist.append(GuildNameSlot)
					tempguildlankingslotlist.append(MemberCountSlot)
					tempguildlankingslotlist.append(ClearTimeSlot)
					self.ResultSlotList[i] = tempguildlankingslotlist
				else:
					self.MyResultSlotList.append(RankingSlot)
					self.MyResultSlotList.append(GuildNameSlot)
					self.MyResultSlotList.append(MemberCountSlot)
					self.MyResultSlotList.append(ClearTimeSlot)

				## °á°ú ¸ñ·Ï ¹öÆ°
				itemSlotButtonImage = ui.MakeButton(self, 21, yPos, "", "d:/ymir work/ui/game/guild/dragonlairranking/", "ranking_list_button01.sub", "ranking_list_button02.sub", "ranking_list_button02.sub")
				itemSlotButtonImage.Show()
				itemSlotButtonImage.Disable()
				self.Children.append(itemSlotButtonImage)

				if i < self.MAX_LINE_COUNT:
					self.ResultButtonList.append(itemSlotButtonImage)

		except:
			import exception
			exception.Abort("GuildWindow_GuildDragonLairWindow.MakeUiBoard")

	def RefreshDungeonRanking(self):
		self.AllClear()

		dungeonRankingType = constInfo.dungeonRanking["ranking_type"]
		dungeonRankingList = constInfo.dungeonRanking["ranking_list"]
		dungeonMyRanking = constInfo.dungeonRanking["my_ranking"]

		if not dungeonRankingList:
			return

		if dungeonRankingType == 1:
			self.dungeonRankingTitleName.SetText(uiScriptLocale.DUNGEON_RANKING_TYPE1)
			self.dungeonRankingResultPoints.SetText(uiScriptLocale.DUNGEON_RANKING_POINT_TYPE1)
		elif dungeonRankingType == 2:
			self.dungeonRankingTitleName.SetText(uiScriptLocale.DUNGEON_RANKING_TYPE2)
			self.dungeonRankingResultPoints.SetText(uiScriptLocale.DUNGEON_RANKING_POINT_TYPE2)
		elif dungeonRankingType == 3:
			self.dungeonRankingTitleName.SetText(uiScriptLocale.DUNGEON_RANKING_TYPE3)
			self.dungeonRankingResultPoints.SetText(uiScriptLocale.DUNGEON_RANKING_POINT_TYPE3)

		for line, ResultSlotList in self.ResultSlotList.items():
			nowindex = line + self.NowStartLineNumber

			if nowindex >= len(dungeonRankingList):
				break

			rankingData = dungeonRankingList[nowindex]

			ResultSlotList[self.SLOT_RANKING].SetText(str(nowindex+1))
			ResultSlotList[self.SLOT_PLAYER_NAME].SetText(str(rankingData[0]))
			ResultSlotList[self.SLOT_PLAYER_LEVEL].SetText(str(rankingData[1]))
			if dungeonRankingType == 2:
				ResultSlotList[self.SLOT_POINT_TYPE].SetText(self.FormatTime(rankingData[2]))
			else:
				ResultSlotList[self.SLOT_POINT_TYPE].SetText(str(rankingData[2]))
			self.ResultButtonList[line].Show()

		if len(dungeonMyRanking) > 0:
			myrankingData = dungeonMyRanking[0]

			self.MyResultSlotList[self.SLOT_RANKING].SetText(str(myrankingData[0]))
			self.MyResultSlotList[self.SLOT_PLAYER_NAME].SetText(str(myrankingData[1]))
			self.MyResultSlotList[self.SLOT_PLAYER_LEVEL].SetText(str(myrankingData[2]))
			if dungeonRankingType == 2:
				self.MyResultSlotList[self.SLOT_POINT_TYPE].SetText(self.FormatTime(myrankingData[3]))
			else:
				self.MyResultSlotList[self.SLOT_POINT_TYPE].SetText(str(myrankingData[3]))
		else:
			self.MyResultSlotList[self.SLOT_RANKING].SetText("-")
			self.MyResultSlotList[self.SLOT_PLAYER_NAME].SetText("-")
			self.MyResultSlotList[self.SLOT_PLAYER_LEVEL].SetText("-")
			self.MyResultSlotList[self.SLOT_POINT_TYPE].SetText("-")

		# self.dungeonRankingScrollBar.SetMiddleBarSize(float(self.MAX_LINE_COUNT) / float(self.CheckNowItemCount()))

	def FormatTime(self, seconds):
		if seconds == 0:
			return 0

		m, s = divmod(seconds, 60)
		h, m = divmod(m, 60)

		return "%d:%02d:%02d" % (h, m, s)

	def AllClear(self):
		for line, ResultSlotList in self.ResultSlotList.items():
			ResultSlotList[self.SLOT_RANKING].SetText("")
			ResultSlotList[self.SLOT_PLAYER_NAME].SetText("")
			ResultSlotList[self.SLOT_PLAYER_LEVEL].SetText("")
			ResultSlotList[self.SLOT_POINT_TYPE].SetText("")
			self.ResultButtonList[line].SetUp()
			self.ResultButtonList[line].Hide()

		self.MyResultSlotList[self.SLOT_RANKING].SetText("-")
		self.MyResultSlotList[self.SLOT_PLAYER_NAME].SetText("-")
		self.MyResultSlotList[self.SLOT_PLAYER_LEVEL].SetText("-")
		self.MyResultSlotList[self.SLOT_POINT_TYPE].SetText("-")

	def Close(self):
		self.isLoaded = False
		self.Hide()

	def OnPressEscapeKey(self):
		self.Close()
		return True

	def CheckNowItemCount(self):
		if len(constInfo.dungeonRanking["ranking_list"]) <= self.MAX_LINE_COUNT:
			return self.MAX_LINE_COUNT
		else:
			return len(constInfo.dungeonRanking["ranking_list"])

	def OnScrollControl(self):
		nowitemcount = 0
		if len(constInfo.dungeonRanking["ranking_list"]) <= self.MAX_LINE_COUNT :
			nowitemcount = 0
		else:
			nowitemcount = (len(constInfo.dungeonRanking["ranking_list"]) - self.MAX_LINE_COUNT)

		pos = self.dungeonRankingScrollBar.GetPos() * nowitemcount

		if not int(pos) == self.NowStartLineNumber:
			self.NowStartLineNumber = int(pos)
			self.RefreshDungeonRanking()

	def OnMouseWheel(self, nLen):
		if nLen > 0:
			self.dungeonRankingScrollBar.OnUp()
		else:
			self.dungeonRankingScrollBar.OnDown()
		return True

	def Open(self):
		if not self.isLoaded:
			self.LoadDialog()

		self.NowStartLineNumber = 0
		self.dungeonRankingScrollBar.SetPos(0)

		self.SetCenterPosition()
		self.SetTop()
		self.Show()