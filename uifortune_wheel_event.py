import lines as ui
import qu_app
import qu_chat
import qu_item
import qu_net
from random import shuffle
import uiCommon
import uiToolTip
import localeInfo, uiScriptLocale
import wndMgr

global blinkCount, drawStarted, resetAfterTime

MK_PRICE = 150
SM_PRICE = 200

class FortuneWheelEvent(ui.BoardWithTitleBarCheck):
	def __init__(self):
		ui.BoardWithTitleBarCheck.__init__(self)

		self.POS = [	[179, 60], 
							[216, 65],
							[233, 85],
							[247, 125],
							[250, 177],
							[247, 216],
							[234, 235],
							[217, 246],
							[179, 252],
							[126, 251],
							[88, 231],
							[63, 215],
							[61, 178],
							[65, 128],
							[87, 86],
							[131, 65]
						  ]
		self.ITEMS_POS = [	[212-14, 91-17], 
							[255-14, 103-17],
							[291-14, 126-17],
							[315-14, 166-17],
							[323-14, 207-17],
							[312-14, 248-15],
							[292-14, 291-17],
							[255-14, 320-17],
							[210-14, 327-17],
							[168-14, 311-17],
							[132-14, 287-17],
							[109-14, 253-17],
							[94-14, 209-17],
							[105-14, 166-17],
							[129-14, 127-17],
							[164-14, 102-17]
						  ]
		self.halfCircle = {}
		self.card = {}
		self.itemImage = {}
		self.itemVnums = {}
		self.check_item = 0
		
		global blinkCount, drawStarted, resetAfterTime
		drawStarted = FALSE
		blinkCount = 0
		resetAfterTime = FALSE

		self.actualHalfCircleIndex = 0
		self.drawStartFrom = 0
		self.nextHalfCircleChangeTime = 0
		self.fullCircles = 10
		self.changeHalfCircleCount = 0
		self.rewardVnum = 0
		self.MainRewardVnum = 0
		self.price_count1 = 0
		self.price_count2 = 0
		self.check_box = False
		self.check_box2 = False
		self.check_box2_time = 0
		self.EffectItem = None
		# self.priceInput = 0
		# self.CountMoney = 0
		self.random_roll = 0
		self.random_roll2 = 0
		
		self.rewardTextLine = {}
		
		self.BuildWindow()

	def __del__(self):
		ui.BoardWithTitleBarCheck.__del__(self)
	
	def BuildWindow(self):
		self.SetSize(440, 465)	
		self.AddFlag("float")
		self.AddFlag("movable")
		self.SetTitleName(localeInfo.FORTUNE_WHEEL_TEXT_EVENT_1)
		self.SetCloseEvent(ui.__mem_func__(self.UserClose))
		self.SetCheckEvent(ui.__mem_func__(self.OpenRewardList))
		self.SetCenterPosition()

		self.Board = ui.ImageBox()
		self.Board.SetParent(self)
		self.Board.LoadImage("d:/ymir work/ui/gui_graphic/wheel_event/bg.png")
		self.Board.SetPosition(10, 35)
		
		for i in xrange(len(self.POS)):
			(x, y) = self.POS[i]
			self.halfCircle[i] = self.Image(self.Board, x, y, "d:/ymir work/ui/gui_graphic/wheel_event/%d.png"%(i+1))
			self.halfCircle[i].Hide() #aa
			

		self.drawBtn = self.Button(self.Board, "", "", 144, 145, self.DrawStart, "d:/ymir work/ui/gui_graphic/wheel_event/los1.png", "d:/ymir work/ui/gui_graphic/wheel_event/los2.png", "d:/ymir work/ui/gui_graphic/wheel_event/los3.png")
		self.drawBtn.SetTop()
		
		self.PriceText=ui.TextLine()
		self.PriceText.SetParent(self.drawBtn)
		self.PriceText.SetSize(0, 0)
		self.PriceText.SetWindowHorizontalAlignCenter()
		self.PriceText.SetHorizontalAlignCenter()
		self.PriceText.SetOutline()
		self.PriceText.SetPosition(2, 30)
		self.PriceText.SetPackedFontColor(0xFFffd200)
		self.PriceText.SetFontName("Tahoma:16")
		self.PriceText.SetText("1 x Los")
		self.PriceText.Show()
		
		self.checkBox2 = ui.CheckBoxAlune()
		self.checkBox2.SetParent(self.Board)
		self.checkBox2.SetPosition(120, 385)
		self.checkBox2.SetEvent(ui.__mem_func__(self.CheckBoxClick2), "ON_CHECK", True)
		self.checkBox2.SetEvent(ui.__mem_func__(self.CheckBoxClick2), "ON_UNCKECK", False)
		self.checkBox2.SetCheckStatus(self.check_box2)
		self.checkBox2.SetTextInfo("Losuj automatycznie w kole losu")
		self.checkBox2.Show()
		
		self.EffectItem = ui.AniImageBox()
		self.EffectItem.SetParent(self.Board)
		self.EffectItem.AddFlag("not_pick")
		for i in xrange(8):
			self.EffectItem.AppendImage("D:/Ymir Work/UI/special_effect/effect/boom_eff%d.sub" % (i+1))
		self.EffectItem.SetScale(0.75, 0.75)
		self.EffectItem.Hide()
		
		self.EffectMainReward= ui.AniImageBox()
		self.EffectMainReward.SetParent(self.drawBtn)
		self.EffectMainReward.AddFlag("not_pick")
		for i in xrange(8):
			self.EffectMainReward.AppendImage("D:/Ymir Work/UI/minigame/rumi/card_completion_effect/card_completion_text_effect%d.sub" % (i+1))
		self.EffectMainReward.SetPosition(-15, 0)
		self.EffectMainReward.Hide()
		
		self.EffectMainReward2= ui.AniImageBox()
		self.EffectMainReward2.SetParent(self.drawBtn)
		self.EffectMainReward2.AddFlag("not_pick")
		for i in xrange(8):
			self.EffectMainReward2.AppendImage("D:/Ymir Work/UI/minigame/rumi/card_completion_effect/card_completion_eff%d.sub" % (i+1))
		self.EffectMainReward2.SetPosition(10, 30)
		self.EffectMainReward2.Hide()
		
		self.reward_board = FortuneRewardWindowEvent()

		# self.priceInput = ui.ImageBox()
		# self.priceInput.SetParent(self.Board)
		# self.priceInput.SetWindowHorizontalAlignCenter()
		# self.priceInput.LoadImage("d:/ymir work/ui/gui_graphic/wheel_event/input1.png")
		# self.priceInput.SetPosition(0, 390)
		# self.priceInput.Show()

		# self.CountMoney = ui.TextLine()
		# self.CountMoney.SetParent(self.priceInput)
		# self.CountMoney.SetWindowHorizontalAlignCenter()
		# self.CountMoney.SetHorizontalAlignCenter()
		# self.CountMoney.SetPosition(8, 8)
		# self.CountMoney.SetPackedFontColor(0xFFeccf98)
		# self.CountMoney.SetFontName("Tahoma:12")
		# self.CountMoney.SetText("%s" % (localeInfo.NumberToMoneyStringUnit((self.price_count1))))
		# self.CountMoney.Show()
		
		self.toolTipButton = uiToolTip.ToolTip()
		self.toolTipButton.Hide()
		
		self.toolTipButton2 = uiToolTip.ItemToolTip()
		self.toolTipButton2.Hide()
			
		for i in xrange(len(self.ITEMS_POS)):
			(x, y) = self.ITEMS_POS[i]
			self.itemImage[i] = ui.ExpandedImageBox()
			self.itemImage[i].SetParent(self.Board)
			# self.itemImage[i].AddFlag("not_pick")
			self.itemImage[i].SetPosition(x, y)
			self.itemImage[i].LoadImage("d:/ymir work/ui/gui_graphic/wheel/q_mark.tga")
			self.itemImage[i].SetEvent(ui.__mem_func__(self.EventProgress), "mouse_over_in", i)
			self.itemImage[i].SetEvent(ui.__mem_func__(self.EventProgress), "mouse_over_out", i)
			self.itemImage[i].Show()

		self.Board.Hide()
		self.Hide()
		
	def OverInToolTip(self, statDesc):	
		arglen = len(str(statDesc))
		pos_x, pos_y = wndMgr.GetMousePosition()
			
		self.toolTipButton.ClearToolTip()
		self.toolTipButton.SetThinBoardSize(6 * arglen)
		self.toolTipButton.SetToolTipPosition(pos_x + 5, pos_y - 30)
		self.toolTipButton.AppendTextLine(statDesc, 0xFF56989e)
		self.toolTipButton.Show()
		
	def OverOutToolTip(self) :
		if self.toolTipButton.IsShow():
			self.toolTipButton.Hide()
		if self.toolTipButton2.IsShow():
			self.toolTipButton2.Hide()
		
	def OnOverInItem(self, index):
		self.toolTipButton2.ClearToolTip()
		self.toolTipButton2.SetItemToolTip(self.itemVnums[index])
		self.toolTipButton2.Show()
		
	def EventProgress(self, event_type, idx) :
		if "mouse_over_in" == str(event_type) :
			if idx == 99 :
				self.OverInToolTip(localeInfo.FORTUNE_WHEEL_TEXT_2)
			else:
				if self.check_item > 0:
					self.OnOverInItem(idx)
				else:
					self.OverInToolTip(localeInfo.FORTUNE_WHEEL_TEXT_3) 
		elif "mouse_over_out" == str(event_type) :
			self.OverOutToolTip()
		else:
			return
		
	def OpenRewardList(self):
		if self.reward_board.IsShow():
			self.reward_board.Close()
		else:
			self.reward_board.Open()
			
	def CheckBoxClick2(self, checkType, autoFlag):
		self.check_box2 = autoFlag

	def DrawStart(self):
		self.random_roll = qu_app.GetRandom(25, 40)
		self.random_roll2 = qu_app.GetRandom(300, 400)
		qu_net.GetPetLevelWithServer("/fortune_wheel_event start")

	def DrawStartFromServer(self, reward, main_reward, itemsStr):
		self.rewardVnum = reward
		self.MainRewardVnum = main_reward
		items = itemsStr.split(",")
		items.append(str(main_reward))
		shuffle(items)
		
		for i in xrange(len(items)):
			vnum = int(items[i])
			self.itemVnums[i] = vnum
			self.check_item = 1
			qu_item.LoadShining(vnum)
			w, h = qu_item.GetItemSize()
			h = h*32
				
			(x, y) = self.ITEMS_POS[i]
			if h < 64:
				h = 64
				self.itemImage[i].SetPosition(x, y)
			else:
				self.itemImage[i].SetPosition(x, y-16)

			self.itemImage[i].LoadImage(qu_item.GetIconImageFileName())
			if h == 96:
				self.itemImage[i].SetScale(0.75,65.0/float(h))
			else:
				self.itemImage[i].SetScale(1.0,64.0/float(h))
			if vnum == int(main_reward):
				self.EffectItem.SetPosition(x-33, y-41)
				self.EffectItem.SetDelay(15)
				self.EffectItem.Show()
		
		global drawStarted
		drawStarted = TRUE
		self.nextHalfCircleChangeTime = qu_app.GetGlobalTime()
		self.drawStartFrom = qu_app.GetRandom(0, len(self.halfCircle)-1)

		# self.drawBtn.Down()
		self.drawBtn.Disable()

	def OnDrawEnd(self):
		global blinkCount, drawStarted
		drawStarted = FALSE
		self.nextHalfCircleChangeTime = qu_app.GetGlobalTime()+600
		blinkCount = 5
		qu_net.GetPetLevelWithServer("/fortune_wheel_event draw_end")


	def TextLine(self, parent, textlineText, x, y):
		textline = ui.TextLine()
		textline.SetParent(parent)
		textline.SetPosition(x, y)
		textline.SetPackedFontColor(0xFFE5C188)
		textline.SetText(textlineText)
		textline.Show()
		return textline

	def Image(self, parent, x, y, img):
		image = ui.ImageBox()
		image.SetParent(parent)
		image.SetPosition(x, y)
		image.LoadImage(img)
		image.Show()
		return image

	def Button(self, parent, buttonName, tooltipText, x, y, func, UpVisual, OverVisual, DownVisual):
		button = ui.Button()
		button.SetParent(parent)
		button.SetPosition(x, y)
		button.SetUpVisual(UpVisual)
		button.SetOverVisual(OverVisual)
		button.SetDownVisual(DownVisual)
		button.SetText(buttonName)
		button.SetToolTipText(tooltipText)
		button.Show()
		button.SetEvent(ui.__mem_func__(func))
		return button

	def GetVnumAfterIncBy(self, by):
		next = self.actualHalfCircleIndex+by
		if next > len(self.halfCircle)-1:
			next -= len(self.halfCircle)
		if next > len(self.halfCircle)-1:
			next -= len(self.halfCircle)

		return self.itemVnums[next]

	def OnLoop(self):
		if self.check_box2 == TRUE:
			if self.check_box2_time < qu_app.GetGlobalTime():
				self.check_box2_time = qu_app.GetGlobalTime()+4500
				self.DrawStart()

		global blinkCount, drawStarted, resetAfterTime
		if drawStarted and qu_app.GetGlobalTime() >= self.nextHalfCircleChangeTime:
				self.IncrementActiveHalfCircle()
				if self.fullCircles < 6:
					self.nextHalfCircleChangeTime = qu_app.GetGlobalTime() + 2
				elif self.fullCircles < 10:
					self.nextHalfCircleChangeTime = qu_app.GetGlobalTime() + 10 + ((self.fullCircles-6)*3)
				else:
					self.changeHalfCircleCount += 1
					if self.changeHalfCircleCount == 6:
						self.nextHalfCircleChangeTime = qu_app.GetGlobalTime() + 15 + (self.changeHalfCircleCount)
						if self.GetVnumAfterIncBy(14) != self.rewardVnum:
							self.changeHalfCircleCount -= 1
					elif self.changeHalfCircleCount < 8:
						self.nextHalfCircleChangeTime = qu_app.GetGlobalTime() + self.random_roll + (1.5*self.changeHalfCircleCount)
					elif self.changeHalfCircleCount < 12:
						self.nextHalfCircleChangeTime = qu_app.GetGlobalTime() + self.random_roll + (2.5*self.changeHalfCircleCount)
					elif self.changeHalfCircleCount < 16:
						self.nextHalfCircleChangeTime = qu_app.GetGlobalTime() + self.random_roll + (5*self.changeHalfCircleCount)
					elif self.changeHalfCircleCount < 17:
						self.nextHalfCircleChangeTime = qu_app.GetGlobalTime() + self.random_roll + (10*self.changeHalfCircleCount)
					elif self.changeHalfCircleCount == 19:
						self.nextHalfCircleChangeTime = qu_app.GetGlobalTime() + self.random_roll2
					elif self.changeHalfCircleCount == 20:
						if int(self.MainRewardVnum) == int(self.rewardVnum):
							self.EffectMainReward.ResetFrame()
							self.EffectMainReward.Show()
							
							self.EffectMainReward2.ResetFrame()
							self.EffectMainReward2.Show()
						self.OnDrawEnd()
					else:
						self.nextHalfCircleChangeTime = qu_app.GetGlobalTime() + 15 + (5*self.changeHalfCircleCount)
		elif blinkCount != 0 and qu_app.GetGlobalTime() >= self.nextHalfCircleChangeTime:
			halfCircle = self.halfCircle[self.actualHalfCircleIndex]
			if halfCircle.IsShow():
				halfCircle.Hide() #aa
			else:
				halfCircle.Show()
				blinkCount -= 1
			self.nextHalfCircleChangeTime = qu_app.GetGlobalTime() + 50
			if blinkCount == 0:
				resetAfterTime = TRUE
				self.nextHalfCircleChangeTime = qu_app.GetGlobalTime() + 250
			else:
				self.nextHalfCircleChangeTime = qu_app.GetGlobalTime() + 50
		elif resetAfterTime == TRUE and qu_app.GetGlobalTime() >= self.nextHalfCircleChangeTime:
			resetAfterTime = FALSE
			self.Reset()

			qu_net.GetPetLevelWithServer("/fortune_wheel_event open")

		self.drawBtn.SetTop()

	def IncrementActiveHalfCircle(self):
		self.halfCircle[self.actualHalfCircleIndex].Hide() #aa
		self.actualHalfCircleIndex += 1
		if self.actualHalfCircleIndex == 16:
			self.actualHalfCircleIndex = 0
		if self.actualHalfCircleIndex == self.drawStartFrom:
			self.fullCircles += 1
		self.halfCircle[self.actualHalfCircleIndex].Show()

	def Reset(self):
		global blinkCount, drawStarted, resetAfterTime
		drawStarted = FALSE
		blinkCount = 0
		resetAfterTime = FALSE
		self.actualHalfCircleIndex = 0
		self.drawStartFrom = 0
		self.nextHalfCircleChangeTime = 0
		self.fullCircles = 10
		self.changeHalfCircleCount = 0
		self.rewardVnum = 0
		self.MainRewardVnum = 0
		self.random_roll = 0
		self.random_roll2 = 0
		self.rewardTextLine = {}
		if self.EffectMainReward.IsShow():
			self.EffectMainReward.Hide()
		if self.EffectMainReward2.IsShow():
			self.EffectMainReward2.Hide()
		if self.toolTipButton2.IsShow():
			self.toolTipButton2.Hide()

		self.drawBtn.Enable()
		
		for i in xrange(len(self.halfCircle)):
			self.halfCircle[i].Hide() #aa

		for i in xrange(len(self.card)):
			self.card[i].Reset()

		for i in xrange(len(self.itemImage)):
			(x, y) = self.ITEMS_POS[i]
			self.itemImage[i].SetPosition(x, y)
			self.itemImage[i].LoadImage("d:/ymir work/ui/gui_graphic/wheel/q_mark.tga")
			self.itemImage[i].SetScale(1.0,1.0)

		self.itemVnums = {}
		self.check_item = 0
		self.EffectItem.Hide()

	def OpenWindow(self):
		self.Reset()
		if not self.IsShow():
			self.Board.Show()
			self.Show()
	
	def UserClose(self):
		global blinkCount, drawStarted, resetAfterTime
		if drawStarted == TRUE or blinkCount != 0 or resetAfterTime == TRUE:
			qu_chat.CreadeEmotionSet(qu_chat.CHAT_TYPE_INFO, localeInfo.FORTUNE_WHEEL_TEXT_4)
			return
		qu_net.GetPetLevelWithServer("/fortune_wheel_event close")
		self.Close()

	def Close(self):
		if self.reward_board.IsShow():
			self.reward_board.Close()
		self.Board.Hide()
		self.Hide()

	def OnPressEscapeKey(self):
		if self.IsShow():
			self.UserClose()
			return TRUE
		return FALSE

tab_fortune_item = [
[39200, 2],
[39201, 2],
[39203, 2],
[27832, 15],
[27833, 15],
[27834, 15],
[28810, 2],
[28811, 2],
[28812, 2],
[47550, 5],
[47551, 5],
[47552, 5],
[47601, 1],
[47602, 1],
[47603, 1],
[47604, 1],
[47605, 1],
[47606, 1],
[47607, 1],
[48563, 2],
[48564, 2],
[48565, 2],
[35700, 2],
[35701, 2],
[35702, 2],
[39500, 5],
[39501, 5],
[39502, 5],
[39503, 5],
[37950, 5],
[37951, 5],
[37952, 5],
[37953, 5],
[37954, 5],
[37955, 5],
[51503, 5],
[51513, 2],
[51523, 2],
[84527, 1],#
[84547, 1],
[84543, 1],
[84518, 1],
[84546, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
[0, 1],
]

class FortuneRewardWindowEvent(ui.ScriptWindow):
	def __init__(self):
		ui.ScriptWindow.__init__(self)
		self.isLoaded = 0
		self.titleBar = None
		self.checkbuttonInformation = None
		self.slots1 = 0
		self.slots2 = 9*15

	def __del__(self):
		ui.ScriptWindow.__del__(self)

	def Destroy(self):
		self.ClearDictionary()
		self.titleBar = None
		self.checkbuttonInformation = None
		self.slots1 = 0
		self.slots2 = 9*15

	def LoadWindow(self):
		if self.isLoaded:
			return
		
		self.isLoaded = 1
		
		try:
			pyScrLoader = ui.PythonScriptLoader()
			pyScrLoader.LoadScriptFile(self, "UIScript/fortune_reward.py")
			
		except:
			import exception
			exception.Abort("FortuneReward.LoadDialog.LoadScript")
		
		try:
			self.titleBar = self.GetChild("TitleBar")
			self.slot_reward = self.GetChild("slot_reward")	
			self.slot_reward.SetOverInItemEvent(ui.__mem_func__(self.OnOverInItem))
			self.slot_reward.SetOverOutItemEvent(ui.__mem_func__(self.OnOverOutItem))

		except:
			import exception
			exception.Abort("FortuneReward.LoadDialog.BindObject")

		self.titleBar.SetCloseEvent(ui.__mem_func__(self.Close))
		self.tooltipItem = uiToolTip.ItemToolTip()
		self.tooltipItem.Hide()

	def Open(self):
		self.LoadWindow()
		self.SetCenterPosition()
		self.SetItemSlotsLoad()
		self.Show()
		self.SetTop()

	def SetItemSlotsLoad(self):
		for i in xrange(len(tab_fortune_item)):
			if tab_fortune_item[i][0] == 0:
				continue
			slot = i
			if tab_fortune_item[i][1] == 1:
				tab_fortune_item[i][1] = 0
			self.slot_reward.SetItemSlot(slot, tab_fortune_item[i][0], tab_fortune_item[i][1])
		
	def Close(self):
		self.Hide()

	def OnOverInItem(self, selectedSlotPos):
		self.tooltipItem.ClearToolTip()
		self.tooltipItem.SetItemToolTip(tab_fortune_item[selectedSlotPos][0])
		self.tooltipItem.Show()

	def OnOverOutItem(self):
		if self.tooltipItem:
			self.tooltipItem.HideToolTip()

	def OnPressEscapeKey(self):
		self.Close()
		return True
