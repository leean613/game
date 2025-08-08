#-*- coding: iso-8859-1 -*-

import lines as ui
import math
import qu_chat as chat
import qu_app as app
import localeInfo
import uiToolTip
import constInfo
import qu_player as player
import skill
import chr
import qu_net as net
import uiCommon
import qu_item
import colorInfo

JOB_WARRIOR		= 0
JOB_ASSASSIN	= 1
JOB_SURA		= 2
JOB_SHAMAN		= 3

JOB_NAME = {	JOB_WARRIOR  : localeInfo.JOB_WARRIOR,
				JOB_ASSASSIN : localeInfo.JOB_ASSASSIN,
				JOB_SURA 	 : localeInfo.JOB_SURA,
				JOB_SHAMAN 	 : localeInfo.JOB_SHAMAN,
}
			
SKILL_GROUP_NAME_DICT = {
	JOB_WARRIOR		: { 1 : localeInfo.SKILL_GROUP_WARRIOR_1,	2 : localeInfo.SKILL_GROUP_WARRIOR_2, 	},
	JOB_ASSASSIN	: { 1 : localeInfo.SKILL_GROUP_ASSASSIN_1,	2 : localeInfo.SKILL_GROUP_ASSASSIN_2,	},
	JOB_SURA		: { 1 : localeInfo.SKILL_GROUP_SURA_1,		2 : localeInfo.SKILL_GROUP_SURA_2, 		},
	JOB_SHAMAN		: { 1 : localeInfo.SKILL_GROUP_SHAMAN_1,	2 : localeInfo.SKILL_GROUP_SHAMAN_2, 	},
}

SKILL_GROUP_IMGS = {
	JOB_WARRIOR		: { 1 : "body",		2 : "mental", 	},
	JOB_ASSASSIN	: { 1 : "dagger",	2 : "archer",	},
	JOB_SURA		: { 1 : "wp",		2 : "bm", 		},
	JOB_SHAMAN		: { 1 : "smok",		2 : "healer", 	},
}
# TODO: ZMIEN SKILLE PASYWNE BO NIE BYLO W playersettingmodule
PASSIVE_SKILL_START_INDEX = 101
PASSIVE_SKILL_INDEX_DICT = (122, 129, 121, 130, 240, 241, 242, 243, 244, 245, 246, 247, 248, 249, 250, 251, 252, 253,)

RACE_WARRIOR_M	= 0
RACE_ASSASSIN_W	= 1
RACE_SURA_M		= 2
RACE_SHAMAN_W	= 3
RACE_WARRIOR_W	= 4
RACE_ASSASSIN_M	= 5
RACE_SURA_W		= 6
RACE_SHAMAN_M	= 7
FACE_IMAGE_DICT = {
	RACE_WARRIOR_M	: "alune_img/char_trade/warrior_m_bg.png",
	RACE_WARRIOR_W	: "alune_img/char_trade/warrior_w_bg.png",
	RACE_ASSASSIN_M	: "alune_img/char_trade/ninja_m_bg.png",
	RACE_ASSASSIN_W	: "alune_img/char_trade/ninja_w_bg.png",
	RACE_SURA_M		: "alune_img/char_trade/sura_m_bg.png",
	RACE_SURA_W		: "alune_img/char_trade/sura_w_bg.png",
	RACE_SHAMAN_M	: "alune_img/char_trade/shaman_m_bg.png",
	RACE_SHAMAN_W	: "alune_img/char_trade/shaman_w_bg.png",
}

EQ_SLOTS = (
	{"index":0, "x":41,  "y":40,  "width":32, "height":64},
	{"index":1, "x":41,  "y":4,   "width":32, "height":32},
	{"index":2, "x":41,  "y":147, "width":32, "height":32},
	{"index":3, "x":78,  "y":69,  "width":32, "height":32},
	{"index":4, "x":5, 	 "y":5,   "width":32, "height":96},
	{"index":5, "x":117, "y":87,  "width":32, "height":32},
	{"index":6, "x":117, "y":55,  "width":32, "height":32},
	{"index":7, "x":5,  "y":116, "width":32, "height":32},
	{"index":8, "x":79, "y":116, "width":32, "height":32},
	{"index":10, "x":78,  "y":37,  "width":32, "height":32},
	{"index":31, "x":5,	"y":152, "width":32, "height":32},	# TODO: TU SOBIE ZMIEN INDEX NA qu_item.EQUIPMENT_UNIQUE3 - ILOSC_SLOTOW_W_INWENTORKU
	{"index":32, "x":79,"y":152, "width":32, "height":32},	# TODO: TU SOBIE ZMIEN INDEX NA qu_item.EQUIPMENT_UNIQUE4 - ILOSC_SLOTOW_W_INWENTORKU
	{"index":30, "x":41,"y":110, "width":32, "height":32},	# TODO: TU SOBIE ZMIEN INDEX NA qu_item.EQUIPMENT_BELT - ILOSC_SLOTOW_W_INWENTORKU
	{"index":33, "x":117,"y":119, "width":32, "height":32},	# TODO: TU SOBIE ZMIEN INDEX NA qu_item.EQUIPMENT_TALISMAN - ILOSC_SLOTOW_W_INWENTORKU
	{"index":175, "x":117,"y":4, "width":32, "height":32},	# TODO: TU SOBIE ZMIEN INDEX NA qu_item.EQUIPMENT_EVENT - ILOSC_SLOTOW_W_INWENTORKU
)

COSTUME_START_INDEX = 19	# TODO: TU ZMIEN NA SLOT NA KTORY ZACZYNAJA CI SIE KOSTIUMY - ILOSC_SLOTOW_W_INWENTORKU
COSTUME_SLOTS = (
	{"index":COSTUME_START_INDEX+0, "x":67, "y":57, "width":48, "height":64},
	{"index":COSTUME_START_INDEX+1, "x":67, "y": 21, "width":11, "height":32},
	{"index":COSTUME_START_INDEX+2, "x":11, "y":138, "width":32, "height":32},
	{"index":COSTUME_START_INDEX+3, "x":75, "y":138, "width":32, "height":32},
	{"index":COSTUME_START_INDEX+4, "x":43, "y":138, "width":32, "height":32},
	{"index":COSTUME_START_INDEX+5, "x":11, "y":171, "width":32, "height":32},
	{"index":COSTUME_START_INDEX+6, "x":43, "y":171, "width":32, "height":32},
	{"index":COSTUME_START_INDEX+7, "x":75, "y":171, "width":32, "height":32},
	{"index":27, "x":18, "y":25, "width":32, "height":96},
	{"index":121, "x":43, "y":210, "width":32, "height":32},
	{"index":132, "x":11, "y":250, "width":32, "height":32},
	{"index":133, "x":75, "y":250, "width":32, "height":32},
)

TROFEUM_START_INDEX = 47
TROPHY_SLOTS = (
	{"index":TROFEUM_START_INDEX+0, "x":74, "y":97, "width":32, "height":32},
	{"index":TROFEUM_START_INDEX+1, "x":196, "y":98, "width":32, "height":32},
	{"index":TROFEUM_START_INDEX+2, "x":136, "y":189, "width":32, "height":32},
	{"index":TROFEUM_START_INDEX+3, "x":49, "y":231, "width":32, "height":32},
	{"index":TROFEUM_START_INDEX+4, "x":18, "y":17, "width":32, "height":32},
	{"index":TROFEUM_START_INDEX+5, "x":379, "y":17, "width":32, "height":32},
	{"index":TROFEUM_START_INDEX+6, "x":18, "y":425, "width":32, "height":32},
	{"index":TROFEUM_START_INDEX+7, "x":379, "y":425, "width":32, "height":32},
	{"index":TROFEUM_START_INDEX+8, "x":255, "y":318, "width":32, "height":32},
	{"index":TROFEUM_START_INDEX+9, "x":207, "y":187, "width":32, "height":32},
	{"index":TROFEUM_START_INDEX+10, "x":126, "y":288, "width":32, "height":32},
	{"index":TROFEUM_START_INDEX+11, "x":315, "y":124, "width":32, "height":32},
	{"index":TROFEUM_START_INDEX+12, "x":139, "y":47, "width":32, "height":32},
	{"index":TROFEUM_START_INDEX+13, "x":276, "y":189, "width":32, "height":32},
	{"index":TROFEUM_START_INDEX+14, "x":366, "y":193, "width":32, "height":32},
	{"index":TROFEUM_START_INDEX+15, "x":344, "y":302, "width":32, "height":32},
	{"index":TROFEUM_START_INDEX+16, "x":203, "y":260, "width":32, "height":32},
	{"index":TROFEUM_START_INDEX+17, "x":308, "y":375, "width":32, "height":32},
	{"index":TROFEUM_START_INDEX+18, "x":185, "y":399, "width":32, "height":32},
	{"index":TROFEUM_START_INDEX+19, "x":88, "y":330, "width":32, "height":32},
	{"index":TROFEUM_START_INDEX+20, "x":251, "y":31, "width":32, "height":32},
	{"index":TROFEUM_START_INDEX+22, "x":36, "y":154, "width":32, "height":32},
	{"index":TROFEUM_START_INDEX+23, "x":292, "y":247, "width":32, "height":32},
	{"index":TROFEUM_START_INDEX+24, "x":314, "y":52, "width":32, "height":32},
	{"index":TROFEUM_START_INDEX+25, "x":25, "y":301, "width":32, "height":32},
	{"index":TROFEUM_START_INDEX+26, "x":93, "y":401, "width":32, "height":32},
)

ARTIFACT_START_INDEX = 97
ARTI1_SLOTS = (
	{"index":ARTIFACT_START_INDEX+0, "x":146, "y":80, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX+1, "x":146, "y":140, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX+2, "x":147, "y":193, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX+3, "x":258, "y":193, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX+4, "x":35, "y":193, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX+5, "x":85, "y":258, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX+6, "x":146, "y":258, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX+7, "x":208, "y":258, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX+8, "x":115, "y":320, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX+9, "x":177, "y":320, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX+10, "x":146, "y":377, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX+11, "x":146, "y":435, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX+12, "x":48, "y":345, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX+13, "x":243, "y":345, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX+14, "x":37, "y":127, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX+15, "x":257, "y":128, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX+16, "x":19, "y":286, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX+17, "x":270, "y":285, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX+18, "x":20, "y":448, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX+19, "x":145, "y":513, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX+20, "x":212, "y":478, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX+21, "x":81, "y":478, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX+22, "x":38, "y":540, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX+23, "x":254, "y":540, "width":32, "height":32},
	{"index":135, "x":270, "y":446, "width":32, "height":32},
	{"index":136, "x":74, "y":403, "width":32, "height":32},
	{"index":137, "x":217, "y":403, "width":32, "height":32},
	{"index":138, "x":15, "y":394, "width":32, "height":32},
	{"index":139, "x":276, "y":396, "width":32, "height":32},
)

ARTIFACT_START_INDEX2 = 145
ARTI2_SLOTS = (
	{"index":ARTIFACT_START_INDEX2+0, "x":118+3+51, "y":28, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX2+1, "x":204+3+36, "y":28, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX2+2, "x":290+3+14, "y":27, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX2+3, "x":360+2, "y":79, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX2+4, "x":360+2, "y":164, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX2+5, "x":290+3, "y":215, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX2+6, "x":204+2, "y":215, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX2+7, "x":249, "y":122, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX2+8, "x":118+2, "y":215, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX2+9, "x":48+3, "y":165, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX2+10, "x":48+2, "y":78, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX2+11, "x":165, "y":123, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX2+12, "x":105, "y":25, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX2+13, "x":25, "y":22, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX2+14, "x":382, "y":21, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX2+15, "x":381, "y":226, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX2+16, "x":27, "y":226, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX2+17, "x":100, "y":123, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX2+18, "x":206, "y":72, "width":32, "height":32},
)

ARTIFACT_START_INDEX3 = 176
ARTI3_SLOTS = (
	{"index":ARTIFACT_START_INDEX3+0, "x":139, "y":43, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX3+1, "x":198, "y":43, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX3+2, "x":80, "y":43, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX3+3, "x":258, "y":43, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX3+4, "x":115, "y":105, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX3+5, "x":168, "y":105, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX3+6, "x":223, "y":105, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX3+7, "x":271, "y":277, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX3+8, "x":330, "y":277, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX3+9, "x":220, "y":339, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX3+10, "x":274, "y":339, "width":32, "height":32},
	#pyra25
	{"index":ARTIFACT_START_INDEX3+11, "x":403, "y":43, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX3+12, "x":462, "y":43, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX3+13, "x":343, "y":43, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX3+14, "x":523, "y":43, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX3+15, "x":378, "y":106, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX3+16, "x":433, "y":106, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX3+17, "x":487, "y":106, "width":32, "height":32},
	{"index":ARTIFACT_START_INDEX3+18, "x":328, "y":339, "width":32, "height":32},
)

SYMBOL_START_INDEX = 41
SYMBOL_SLOTS = (
	{"index":SYMBOL_START_INDEX+0, "x":71, "y":28, "width":32, "height":32},
	{"index":SYMBOL_START_INDEX+1, "x":164, "y":28, "width":32, "height":32},
	{"index":SYMBOL_START_INDEX+2, "x":200, "y":99, "width":32, "height":32},
	{"index":SYMBOL_START_INDEX+3, "x":164, "y":168, "width":32, "height":32},
	{"index":SYMBOL_START_INDEX+4, "x":71, "y":168, "width":32, "height":32},
	{"index":SYMBOL_START_INDEX+5, "x":35, "y":99, "width":32, "height":32},
	{"index":74, "x":116, "y":96, "width":32, "height":32},
)

FISHING_START_INDEX = 93
FISH_SLOTS = (
	{"index":FISHING_START_INDEX+0, "x":84, "y":9, "width":32, "height":96},
	{"index":FISHING_START_INDEX+1, "x":30, "y":130, "width":32, "height":32},
	{"index":FISHING_START_INDEX+2, "x":84, "y":130, "width":32, "height":32},
	{"index":FISHING_START_INDEX+3, "x":139, "y":130, "width":32, "height":32},
	{"index":76, "x":29, "y":25, "width":32, "height":64},
	{"index":75, "x":84, "y":184, "width":32, "height":32},
)

INVENTORY_SIZE = player.INVENTORY_PAGE_SIZE * player.INVENTORY_PAGE_COUNT
DS_SLOT_START =	player.DRAGON_SOUL_EQUIPMENT_SLOT_START - INVENTORY_SIZE
DS_SLOT_START_DECK2 =	DS_SLOT_START + player.DRAGON_SOUL_EQUIPMENT_FIRST_SIZE
DS_SLOT_END =	DS_SLOT_START + player.DRAGON_SOUL_EQUIPMENT_FIRST_SIZE*player.DRAGON_SOUL_EQUIPMENT_PAGE_COUNT

# TODO: UZUPELNIJ RANGI
def GetAlignmentGrade(align):
	if (align >= 1000000000):
		return 0
	elif (align >= 800000000):
		return 1
	elif (align >= 600000000):
		return 2
	elif (align >= 500000000):
		return 3
	elif (align >= 400000000):
		return 4
	elif (align >= 200000000):
		return 5
	elif (align >= 100000000):
		return 6
	elif (align >= 50000000):
		return 7
	elif (align >= 35000000):
		return 8
	elif (align >= 20000000):
		return 9
	elif (align >= 15000000):
		return 10
	elif (align >= 8000000):
		return 11
	elif (align >= 6000000):
		return 12
	elif (align >= 3000000):
		return 13
	elif (align >= 1500000):
		return 14
	elif (align >= 800000):
		return 15
	elif (align >= 250000):
		return 16
	elif (align >= 0):
		return 17
	elif (align > -100000):
		return 18
	elif (align > -500000):
		return 19
	elif (align > -1000000):
		return 20

	return 21
	
def GetMasterGrade(master):
	value_align = 1000
	if master >= 10 * value_align and master <= 24 * value_align:
		return 1
	elif master >= 25 * value_align and master <= 44 * value_align:
		return 2
	elif master >= 45 * value_align and master <= 69 * value_align:
		return 3
	elif master >= 70 * value_align and master <= 99 * value_align:
		return 4
	elif master >= 100 * value_align and master <= 149 * value_align:
		return 5
	elif master >= 150 * value_align and master <= 199 * value_align:
		return 6
	elif master >= 200 * value_align and master <= 249 * value_align:
		return 7
	elif master >= 250 * value_align and master <= 279 * value_align:
		return 8
	elif master >= 280 * value_align and master <= 299 * value_align:
		return 9
	elif master >= 300 * value_align and master <= 349 * value_align:
		return 10
	elif master >= 350 * value_align and master <= 399 * value_align:
		return 11
	elif master >= 400 * value_align and master <= 449 * value_align:
		return 12
	elif master >= 450 * value_align and master <= 549 * value_align:
		return 13
	elif master >= 550 * value_align and master <= 649 * value_align:
		return 14
	elif master >= 650 * value_align:
		return 15
	return 0

def GetSkillGrade(skillLevel):
	if skillLevel < 20:
		return 0
	elif skillLevel < 30:
		return 1
	elif skillLevel < 40:
		return 2
	return 3


# TODO: W LoadItemData POPRAW TYPY OKIENIENEK OD DODATKOWEGO EKWIPUNKU

class ShopSearchCharTradeWindow(ui.Window):
	class SimpleCheckBox(ui.Window):
		def __init__(self):
			ui.Window.__init__(self)
			self.AddFlag("float")

			self.isChecked = False

			self.eventFunc = None
			self.eventArgs = None

			self.BuildWindow()

		def __del__(self):
			ui.Window.__del__(self)

		def SAFE_SetEvent(self, func, *args):
			self.eventFunc = ui.__mem_func__(func)
			self.eventArgs = args

		def SetEvent(self, func, *args):
			self.eventFunc = func
			self.eventArgs = args

		def BuildWindow(self):
			self.checkboxNorm = ui.ImageBox()
			self.checkboxNorm.AddFlag("not_pick")
			self.checkboxNorm.SetParent(self)
			self.checkboxNorm.SetPosition(0, 0)
			self.checkboxNorm.LoadImage("alune_img/char_trade/shop_search/check_norm.png")
			self.checkboxNorm.Show()

			self.checkboxHover = ui.ImageBox()
			self.checkboxHover.AddFlag("not_pick")
			self.checkboxHover.SetParent(self)
			self.checkboxHover.SetPosition(0, 0)
			self.checkboxHover.LoadImage("alune_img/char_trade/shop_search/check_hover.png")
			self.checkboxHover.Hide()

			self.checkboxDown = ui.ImageBox()
			self.checkboxDown.AddFlag("not_pick")
			self.checkboxDown.SetParent(self)
			self.checkboxDown.SetPosition(0, 0)
			self.checkboxDown.LoadImage("alune_img/char_trade/shop_search/check_down.png")
			self.checkboxDown.Hide()

			self.SetSize(23, 23)
			self.Show()

		def Unselect(self):
			self.isChecked = False
			if self.IsIn():
				self.checkboxNorm.Hide()
				self.checkboxHover.Show()
			else:
				self.checkboxNorm.Show()
				self.checkboxHover.Hide()
			self.checkboxDown.Hide()

		def IsSelected(self):
			return self.isChecked

		def Select(self):
			self.isChecked = True
			self.checkboxNorm.Hide()
			self.checkboxHover.Hide()
			self.checkboxDown.Show()

		def OnMouseOverIn(self):
			if self.isChecked:
				return
			self.checkboxNorm.Hide()
			self.checkboxHover.Show()
			self.checkboxDown.Hide()

		def OnMouseOverOut(self):
			if self.isChecked:
				return
			if self.isChecked:
				self.checkboxNorm.Hide()
				self.checkboxHover.Hide()
				self.checkboxDown.Show()
			else:
				self.checkboxNorm.Show()
				self.checkboxHover.Hide()
				self.checkboxDown.Hide()

		def OnMouseLeftButtonDown(self):
			if self.isChecked:
				return

			if self.isChecked:
				self.checkboxNorm.Show()
				self.checkboxHover.Hide()
				self.checkboxDown.Hide()
			else:
				self.checkboxNorm.Hide()
				self.checkboxHover.Hide()
				self.checkboxDown.Show()

		def OnMouseLeftButtonUp(self):
			if self.isChecked:
				return
			
			if self.IsIn():
				self.isChecked = not self.isChecked
				self.OnMouseOverOut()
				if self.eventFunc:
					apply(self.eventFunc, self.eventArgs)
			else:
				self.OnMouseOverOut()

	def __init__(self):
		ui.Window.__init__(self)

		self.tooltip = uiToolTip.ItemToolTip()

		self.BuildWindow()

	def __del__(self):
		ui.Window.__del__(self)
	
	def BuildWindow(self):
		self.AddFlag('movable')
		self.AddFlag('float')

		self.Board = ui.BoardWithTitleBar()
		self.Board.SetParent(self)
		#self.Board.SetSize(222, 520)
		self.Board.SetSize(222, 420)
		self.Board.SetPosition(0, 0)
		self.Board.SetTitleName("Wyszukaj postaæ")
		self.Board.SetCloseEvent(ui.__mem_func__(self.Close))
		self.Board.Show()

		self.bg = ui.ImageBox()
		self.bg.AddFlag("attach")
		self.bg.SetParent(self.Board)
		self.bg.SetPosition(6, 30)
		self.bg.LoadImage("alune_img/char_trade/shop_search/bg.png")
		self.bg.Show()

		self.minLevelEditLine = ui.EditLine()
		self.minLevelEditLine.SetParent(self.bg)
		self.minLevelEditLine.SetPosition(40, 50)
		self.minLevelEditLine.SetText("1")
		self.minLevelEditLine.SetMax(3)
		self.minLevelEditLine.SetSize(60, 18)
		self.minLevelEditLine.OnIMEReturn = ui.__mem_func__(self.InputsKillFocus)
		self.minLevelEditLine.OnPressEscapeKey = ui.__mem_func__(self.InputsKillFocus)
		self.minLevelEditLine.Show()

		self.maxLevelEditLine = ui.EditLine()
		self.maxLevelEditLine.SetParent(self.bg)
		self.maxLevelEditLine.SetPosition(128, 50)
		self.maxLevelEditLine.SetText("210")
		self.maxLevelEditLine.SetMax(3)
		self.maxLevelEditLine.SetSize(74, 18)
		self.maxLevelEditLine.OnIMEReturn = ui.__mem_func__(self.InputsKillFocus)
		self.maxLevelEditLine.OnPressEscapeKey = ui.__mem_func__(self.InputsKillFocus)
		self.maxLevelEditLine.Show()

		self.minGloryLevelEditLine = ui.EditLine()
		self.minGloryLevelEditLine.SetParent(self.bg)
		self.minGloryLevelEditLine.SetPosition(40, 81)
		self.minGloryLevelEditLine.SetText("0")
		self.minGloryLevelEditLine.SetMax(3)
		self.minGloryLevelEditLine.SetSize(60, 18)
		self.minGloryLevelEditLine.OnIMEReturn = ui.__mem_func__(self.InputsKillFocus)
		self.minGloryLevelEditLine.OnPressEscapeKey = ui.__mem_func__(self.InputsKillFocus)
		self.minGloryLevelEditLine.Show()

		self.maxGloryLevelEditLine = ui.EditLine()
		self.maxGloryLevelEditLine.SetParent(self.bg)
		self.maxGloryLevelEditLine.SetPosition(128, 81)
		self.maxGloryLevelEditLine.SetText("15")
		self.maxGloryLevelEditLine.SetMax(3)
		self.maxGloryLevelEditLine.SetSize(74, 18)
		self.maxGloryLevelEditLine.OnIMEReturn = ui.__mem_func__(self.InputsKillFocus)
		self.maxGloryLevelEditLine.OnPressEscapeKey = ui.__mem_func__(self.InputsKillFocus)
		self.maxGloryLevelEditLine.Show()

		self.classCheckboxes = {}
		for i in xrange(4):
			self.classCheckboxes[i] = self.SimpleCheckBox()
			self.classCheckboxes[i].SetParent(self.bg)
			self.classCheckboxes[i].SetPosition(14+53*i, 200)
			self.classCheckboxes[i].SAFE_SetEvent(self.OnClickClassCheckbox, i)
			self.classCheckboxes[i].Show()
		self.classCheckboxes[0].Select()
		self.selectedClass = 0

		self.skillGroupImgs = {}
		self.skillGroupCheckBoxes = {}
		for i in xrange(2):
			self.skillGroupImgs[i] = ui.ImageBox()
			self.skillGroupImgs[i].SetParent(self.bg)
			self.skillGroupImgs[i].LoadImage("alune_img/char_trade/shop_search/%s.png"%SKILL_GROUP_IMGS[0][i+1])
			self.skillGroupImgs[i].SetPosition(62+84*i-self.skillGroupImgs[i].GetWidth()/2, 288-self.skillGroupImgs[i].GetHeight()/2)
			self.skillGroupImgs[i].Show()

			self.skillGroupCheckBoxes[i] = self.SimpleCheckBox()
			self.skillGroupCheckBoxes[i].SetParent(self.bg)
			self.skillGroupCheckBoxes[i].SetPosition(50+84*i, 306)
			self.skillGroupCheckBoxes[i].SAFE_SetEvent(self.OnClickSkillGroupCheckbox, i)
			self.skillGroupCheckBoxes[i].Show()
		self.skillGroupCheckBoxes[0].Select()
		self.selectedSkillGroup = 0

		'''self.empiresCheckBoxes = {}
		for i in xrange(2):
			self.empiresCheckBoxes[i] = self.SimpleCheckBox()
			self.empiresCheckBoxes[i].SetParent(self.bg)
			self.empiresCheckBoxes[i].SetPosition(44+100*i, 410)
			self.empiresCheckBoxes[i].SAFE_SetEvent(self.OnClickEmpireCheckbox, i)
			self.empiresCheckBoxes[i].Show()
		self.empiresCheckBoxes[0].Select()
		self.selectedEmpire = 0'''

		self.searchBtn = ui.Button()
		self.searchBtn.SetParent(self.Board)
		self.searchBtn.SetPosition(0, 40)
		self.searchBtn.SetUpVisual("d:/ymir work/ui/public/xlarge_button_01.sub")
		self.searchBtn.SetOverVisual("d:/ymir work/ui/public/xlarge_button_02.sub")
		self.searchBtn.SetDownVisual("d:/ymir work/ui/public/xlarge_button_03.sub")
		self.searchBtn.SetText("Wyszukaj postaæ")
		self.searchBtn.SAFE_SetEvent(self.OnClickStartSearch)
		self.searchBtn.SetWindowHorizontalAlignCenter()
		self.searchBtn.SetWindowVerticalAlignBottom()
		self.searchBtn.Show()

		self.SetSize(self.Board.GetWidth(), self.Board.GetHeight())
		self.SetCenterPosition()
		self.Hide()

	def InputsKillFocus(self):
		if self.minLevelEditLine.IsFocus():
			self.minLevelEditLine.KillFocus()
			return True
		elif self.maxLevelEditLine.IsFocus():
			self.maxLevelEditLine.KillFocus()
			return True
		elif self.minGloryLevelEditLine.IsFocus():
			self.minGloryLevelEditLine.KillFocus()
			return True
		elif self.maxGloryLevelEditLine.IsFocus():
			self.maxGloryLevelEditLine.KillFocus()
			return True
		return False
	
	def OnClickStartSearch(self):
		minLevel = 0 if len(self.minLevelEditLine.GetText()) <= 0 else int(self.minLevelEditLine.GetText())
		maxLevel = 210 if len(self.maxLevelEditLine.GetText()) <= 0 else int(self.maxLevelEditLine.GetText())
		minGloryLevel = 0 if len(self.minGloryLevelEditLine.GetText()) <= 0 else int(self.minGloryLevelEditLine.GetText())
		maxGloryLevel = 15 if len(self.maxGloryLevelEditLine.GetText()) <= 0 else int(self.maxGloryLevelEditLine.GetText())
		
		net.SendCharTradeSearch(minLevel, maxLevel, minGloryLevel, maxGloryLevel, self.selectedClass, self.selectedSkillGroup+1)
		constInfo.search_char_trade = [minLevel, maxLevel, minGloryLevel, maxGloryLevel, self.selectedClass, self.selectedSkillGroup+1]

	def OnClickClassCheckbox(self, classIdx):
		self.classCheckboxes[self.selectedClass].Unselect()
		self.classCheckboxes[classIdx].Select()
		self.selectedClass = classIdx

		for i in xrange(2):
			self.skillGroupImgs[i].LoadImage("alune_img/char_trade/shop_search/%s.png"%SKILL_GROUP_IMGS[classIdx][i+1])
			self.skillGroupImgs[i].SetPosition(62+84*i-self.skillGroupImgs[i].GetWidth()/2, 288-self.skillGroupImgs[i].GetHeight()/2)

	def OnClickSkillGroupCheckbox(self, skillGroupIdx):
		self.skillGroupCheckBoxes[self.selectedSkillGroup].Unselect()
		self.skillGroupCheckBoxes[skillGroupIdx].Select()
		self.selectedSkillGroup = skillGroupIdx

	'''def OnClickEmpireCheckbox(self, empireIdx):
		self.empiresCheckBoxes[self.selectedEmpire].Unselect()
		self.empiresCheckBoxes[empireIdx].Select()
		self.selectedEmpire = empireIdx'''

	def OpenWindow(self):
		self.Show()
		self.SetTop()

	def Close(self):
		self.Hide()

	def OnPressEscapeKey(self):
		if self.IsShow():
			self.Close()
			return True
		return False

class CharTradeInsertWindow(ui.Window):
	def __init__(self):
		ui.Window.__init__(self)

		self.tooltip = uiToolTip.ItemToolTip()
		self.playersData = []
		self.selectedPlayerIdx = -1

		self.questionDialog = None

		self.BuildWindow()

	def __del__(self):
		ui.Window.__del__(self)
	
	def BuildWindow(self):
		self.AddFlag('movable')
		self.AddFlag('float')

		self.Board = ui.BoardWithTitleBar()
		self.Board.SetParent(self)
		self.Board.SetSize(300, 320)
		self.Board.SetPosition(0, 0)
		self.Board.SetTitleName("Wybierz postaæ")
		self.Board.SetCloseEvent(ui.__mem_func__(self.Close))
		self.Board.Show()

		self.step1_window = ui.Window()
		self.step1_window.SetParent(self.Board)
		self.step1_window.SetPosition(6, 50)
		self.step1_window.SetSize(300, 320)
		self.step1_window.Show()

		self.step1_noPlayerTxt = ui.TextLine()
		self.step1_noPlayerTxt.SetParent(self.step1_window)
		self.step1_noPlayerTxt.SetPosition(0, 0)
		self.step1_noPlayerTxt.SetPackedFontColor(0xFFDBDBDB)
		self.step1_noPlayerTxt.SetHorizontalAlignCenter()
		self.step1_noPlayerTxt.SetWindowHorizontalAlignCenter()
		self.step1_noPlayerTxt.SetText("Brak postaci do umieszczenia!")
		self.step1_noPlayerTxt.SetOutline()
		self.step1_noPlayerTxt.Hide()

		self.step1_playerBtns = {}
		for i in xrange(4):
			self.step1_playerBtns[i] = ui.Button()
			self.step1_playerBtns[i].SetParent(self.step1_window)
			self.step1_playerBtns[i].SetPosition(0, 0+30*i)
			self.step1_playerBtns[i].SetUpVisual("d:/ymir work/ui/public/xlarge_button_01.sub")
			self.step1_playerBtns[i].SetOverVisual("d:/ymir work/ui/public/xlarge_button_02.sub")
			self.step1_playerBtns[i].SetDownVisual("d:/ymir work/ui/public/xlarge_button_03.sub")
			self.step1_playerBtns[i].SAFE_SetEvent(self.OnSelectPlayer, i)
			self.step1_playerBtns[i].SetWindowHorizontalAlignCenter()
			self.step1_playerBtns[i].SetText("test")
			self.step1_playerBtns[i].ButtonText.SetPackedFontColor(0xFF98FF33)
			self.step1_playerBtns[i].ButtonText.SetOutline()

		self.step2_window = ui.Window()
		self.step2_window.SetParent(self.Board)
		self.step2_window.SetPosition(6, 50)
		self.step2_window.SetSize(300, 320)
		self.step2_window.Show()

		self.step2_charFaceImg = ui.ImageBox()
		self.step2_charFaceImg.SetParent(self.step2_window)
		self.step2_charFaceImg.SetPosition(12, 0)
		self.step2_charFaceImg.Show()

		self.step2_charFaceFrameImg = ui.ImageBox()
		self.step2_charFaceFrameImg.SetParent(self.step2_charFaceImg)
		self.step2_charFaceFrameImg.SetPosition(-3, -1)
		self.step2_charFaceFrameImg.LoadImage("alune_img/char_trade/char_frame.png")
		self.step2_charFaceFrameImg.Show()
		
		self.name_img = ui.ImageBox()
		self.name_img.SetParent(self.step2_window)
		self.name_img.LoadImage("d:/ymir work/ui/biologui/biolog_input.png")
		self.name_img.SetPosition(85, 5-2)
		self.name_img.Show()

		self.step2_playerNameTxt = ui.TextLine()
		self.step2_playerNameTxt.SetParent(self.name_img)
		self.step2_playerNameTxt.SetWindowHorizontalAlignCenter()
		self.step2_playerNameTxt.SetHorizontalAlignCenter()
		self.step2_playerNameTxt.SetPosition(0, 4)
		self.step2_playerNameTxt.SetPackedFontColor(0xFF98FF33)
		self.step2_playerNameTxt.SetOutline()
		self.step2_playerNameTxt.Show()
		
		self.skill_img = ui.ImageBox()
		self.skill_img.SetParent(self.step2_window)
		self.skill_img.LoadImage("d:/ymir work/ui/biologui/biolog_input.png")
		self.skill_img.SetPosition(85, 25-2)
		self.skill_img.Show()

		self.step2_playerSkillTxt = ui.TextLine()
		self.step2_playerSkillTxt.SetParent(self.skill_img)
		self.step2_playerSkillTxt.SetWindowHorizontalAlignCenter()
		self.step2_playerSkillTxt.SetHorizontalAlignCenter()
		self.step2_playerSkillTxt.SetPosition(0, 4)
		self.step2_playerSkillTxt.SetOutline()
		self.step2_playerSkillTxt.Show()
		
		self.pid_img = ui.ImageBox()
		self.pid_img.SetParent(self.step2_window)
		self.pid_img.LoadImage("d:/ymir work/ui/biologui/biolog_input.png")
		self.pid_img.SetPosition(85, 45-2)
		self.pid_img.Show()

		self.step2_pidTxt = ui.TextLine()
		self.step2_pidTxt.SetParent(self.pid_img)
		self.step2_pidTxt.SetWindowHorizontalAlignCenter()
		self.step2_pidTxt.SetHorizontalAlignCenter()
		self.step2_pidTxt.SetPosition(0, 4)
		self.step2_pidTxt.SetOutline()
		self.step2_pidTxt.Show()

		self.step2_neededTxt = ui.TextLine()
		self.step2_neededTxt.SetParent(self.step2_window)
		self.step2_neededTxt.SetPosition(0, 70)
		self.step2_neededTxt.SetHorizontalAlignCenter()
		self.step2_neededTxt.SetWindowHorizontalAlignCenter()
		self.step2_neededTxt.SetOutline()
		self.step2_neededTxt.SetText("Wymagania do spakowania")
		self.step2_neededTxt.SetPackedFontColor(0xFF61a7ad)
		self.step2_neededTxt.Show()
		
		self.step2_neededTxt2 = ui.TextLine()
		self.step2_neededTxt2.SetParent(self.step2_window)
		self.step2_neededTxt2.SetPosition(0, 70+15)
		self.step2_neededTxt2.SetHorizontalAlignCenter()
		self.step2_neededTxt2.SetWindowHorizontalAlignCenter()
		self.step2_neededTxt2.SetOutline()
		self.step2_neededTxt2.SetText("(Wymagania odœwie¿ane s¹ co 15 minut)")
		self.step2_neededTxt2.Show()

		self.step2_neededLevelTxt = ui.TextLine()
		self.step2_neededLevelTxt.SetParent(self.step2_window)
		self.step2_neededLevelTxt.SetPosition(0, 90+15)
		self.step2_neededLevelTxt.SetHorizontalAlignCenter()
		self.step2_neededLevelTxt.SetWindowHorizontalAlignCenter()
		self.step2_neededLevelTxt.SetOutline()
		self.step2_neededLevelTxt.SetText("Poziom postaci: 150")
		self.step2_neededLevelTxt.Show()

		self.step2_neededSkillTxt = ui.TextLine()
		self.step2_neededSkillTxt.SetParent(self.step2_window)
		self.step2_neededSkillTxt.SetPosition(0, 105+15)
		self.step2_neededSkillTxt.SetHorizontalAlignCenter()
		self.step2_neededSkillTxt.SetWindowHorizontalAlignCenter()
		self.step2_neededSkillTxt.SetOutline()
		self.step2_neededSkillTxt.SetText("Umiejêtnoœæ na poziomie P")
		self.step2_neededSkillTxt.Show()

		self.step2_neededSkillGroupTxt = ui.TextLine()
		self.step2_neededSkillGroupTxt.SetParent(self.step2_window)
		self.step2_neededSkillGroupTxt.SetPosition(0, 120+15)
		self.step2_neededSkillGroupTxt.SetHorizontalAlignCenter()
		self.step2_neededSkillGroupTxt.SetWindowHorizontalAlignCenter()
		self.step2_neededSkillGroupTxt.SetOutline()
		self.step2_neededSkillGroupTxt.SetText("Wybrana œcie¿ka umiejêtnoœci")
		self.step2_neededSkillGroupTxt.Show()

		self.step2_neededNoMarriageTxt = ui.TextLine()
		self.step2_neededNoMarriageTxt.SetParent(self.step2_window)
		self.step2_neededNoMarriageTxt.SetPosition(0, 135+15)
		self.step2_neededNoMarriageTxt.SetHorizontalAlignCenter()
		self.step2_neededNoMarriageTxt.SetWindowHorizontalAlignCenter()
		self.step2_neededNoMarriageTxt.SetOutline()
		self.step2_neededNoMarriageTxt.SetText("Brak ma³¿eñstwa")
		self.step2_neededNoMarriageTxt.Show()

		self.step2_neededNoGuildTxt = ui.TextLine()
		self.step2_neededNoGuildTxt.SetParent(self.step2_window)
		self.step2_neededNoGuildTxt.SetPosition(0, 150+15)
		self.step2_neededNoGuildTxt.SetHorizontalAlignCenter()
		self.step2_neededNoGuildTxt.SetWindowHorizontalAlignCenter()
		self.step2_neededNoGuildTxt.SetOutline()
		self.step2_neededNoGuildTxt.SetText("Brak gildii")
		self.step2_neededNoGuildTxt.Show()

		self.step2_neededNoPolyTxt = ui.TextLine()
		self.step2_neededNoPolyTxt.SetParent(self.step2_window)
		self.step2_neededNoPolyTxt.SetPosition(0, 165+15)
		self.step2_neededNoPolyTxt.SetHorizontalAlignCenter()
		self.step2_neededNoPolyTxt.SetWindowHorizontalAlignCenter()
		self.step2_neededNoPolyTxt.SetOutline()
		self.step2_neededNoPolyTxt.SetText("Brak przemiany w potwora")
		self.step2_neededNoPolyTxt.Show()

		self.step2_neededNoDungeonTxt = ui.TextLine()
		self.step2_neededNoDungeonTxt.SetParent(self.step2_window)
		self.step2_neededNoDungeonTxt.SetPosition(0, 180+15)
		self.step2_neededNoDungeonTxt.SetHorizontalAlignCenter()
		self.step2_neededNoDungeonTxt.SetWindowHorizontalAlignCenter()
		self.step2_neededNoDungeonTxt.SetOutline()
		self.step2_neededNoDungeonTxt.SetText("Brak aktywnego dungeonu")
		self.step2_neededNoDungeonTxt.Show()

		self.step2_neededNoOfflineShopTxt = ui.TextLine()
		self.step2_neededNoOfflineShopTxt.SetParent(self.step2_window)
		self.step2_neededNoOfflineShopTxt.SetPosition(0, 195+15)
		self.step2_neededNoOfflineShopTxt.SetHorizontalAlignCenter()
		self.step2_neededNoOfflineShopTxt.SetWindowHorizontalAlignCenter()
		self.step2_neededNoOfflineShopTxt.SetOutline()
		self.step2_neededNoOfflineShopTxt.SetText("Brak sklepu/Przedmiotów na sklepie")
		self.step2_neededNoOfflineShopTxt.Show()

		self.step2_packCharBtn = ui.Button()
		self.step2_packCharBtn.SetParent(self.step2_window)
		self.step2_packCharBtn.SetPosition(0, 45)
		self.step2_packCharBtn.SetUpVisual("d:/ymir work/ui/public/xlarge_button_01.sub")
		self.step2_packCharBtn.SetOverVisual("d:/ymir work/ui/public/xlarge_button_02.sub")
		self.step2_packCharBtn.SetDownVisual("d:/ymir work/ui/public/xlarge_button_03.sub")
		self.step2_packCharBtn.SAFE_SetEvent(self.OnClickPackCharacter)
		self.step2_packCharBtn.SetWindowHorizontalAlignCenter()
		self.step2_packCharBtn.SetWindowVerticalAlignBottom()
		self.step2_packCharBtn.SetText("Spakuj Postaæ")
		self.step2_packCharBtn.ButtonText.SetOutline()
		self.step2_packCharBtn.Show()
		
		self.SetSize(self.Board.GetWidth(), self.Board.GetHeight())
		self.SetCenterPosition()
		self.Hide()

	def OnClickPackCharacter(self):
		if self.questionDialog == None:
			self.questionDialog = uiCommon.QuestionDialog2()
			self.questionDialog.SetText1("Zostaniesz wylogowany a Skrzynia trafi do Magazynu IS")
			self.questionDialog.SetText2("Czy potwierdzasz dzia³anie?")
			self.questionDialog.SetAcceptEvent(ui.__mem_func__(self.__QuestionDialog_OnAccept))
			self.questionDialog.SetCancelEvent(ui.__mem_func__(self.__QuestionDialog_OnCancel))
		self.questionDialog.Open()
		self.questionDialog.SetTop()

	def __QuestionDialog_OnAccept(self):
		self.Close()
		net.GetPetLevelWithServer("/char_trade_pack %d"%self.playersData[self.selectedPlayerIdx][0])
		self.questionDialog.Close()

	def __QuestionDialog_OnCancel(self):
		self.questionDialog.Close()

	def ClearPlayersData(self):
		self.playersData = []
		self.selectedPlayerIdx = -1
		self.step2_window.Hide()

	def AddPlayerData(self, pid, name, race, level, isSkillGood, skillGroup, isMarried, haveGuild, isPoly, mapIndex, haveOfflineShop):
		self.playersData.append([pid, name, race, level, isSkillGood, skillGroup, isMarried, haveGuild, isPoly, mapIndex, haveOfflineShop])

	def OnSelectPlayer(self, selectedIdx):
		self.selectedPlayerIdx = selectedIdx
		w, h = 300, 325
		self.step1_window.Hide()
		self.step2_window.Show()
		self.Board.SetTitleName("Pakowanie postaci")
		self.Board.SetSize(w, h)
		self.step2_window.SetSize(w-6, h-50)
		self.SetSize(w, h)
		self.SetCenterPosition()

		pData = self.playersData[self.selectedPlayerIdx]

		self.step2_charFaceImg.LoadImage(FACE_IMAGE_DICT[pData[2]])
		self.step2_playerNameTxt.SetText("Lv. %d |cFFFFD74C%s"%(pData[3], pData[1]))
		self.job = chr.RaceToJob(pData[2])
		if pData[5] == 0:
			self.step2_playerSkillTxt.SetText("%s - Brak drogi umiejêtnoœci"%(JOB_NAME[self.job]))
		else:
			self.step2_playerSkillTxt.SetText("%s - %s"%(JOB_NAME[self.job], SKILL_GROUP_NAME_DICT[self.job][pData[5]]))
		self.step2_pidTxt.SetText("ID postaci: %d"%pData[0])

		allGood = True
		if pData[3] >= 150:
			self.step2_neededLevelTxt.SetPackedFontColor(0xFF3DFF4D)
		else:
			self.step2_neededLevelTxt.SetPackedFontColor(0xFFFF3D3D)
			allGood = False

		if pData[4] >= 1:
			self.step2_neededSkillTxt.SetPackedFontColor(0xFF3DFF4D)
		else:
			self.step2_neededSkillTxt.SetPackedFontColor(0xFFFF3D3D)
			allGood = False

		if pData[5] != 0:
			self.step2_neededSkillGroupTxt.SetPackedFontColor(0xFF3DFF4D)
		else:
			self.step2_neededSkillGroupTxt.SetPackedFontColor(0xFFFF3D3D)
			allGood = False

		if pData[6] == 0:
			self.step2_neededNoMarriageTxt.SetPackedFontColor(0xFF3DFF4D)
		else:
			self.step2_neededNoMarriageTxt.SetPackedFontColor(0xFFFF3D3D)
			allGood = False

		if pData[7] == 0:
			self.step2_neededNoGuildTxt.SetPackedFontColor(0xFF3DFF4D)
		else:
			self.step2_neededNoGuildTxt.SetPackedFontColor(0xFFFF3D3D)
			allGood = False

		if pData[8] == 0:
			self.step2_neededNoPolyTxt.SetPackedFontColor(0xFF3DFF4D)
		else:
			self.step2_neededNoPolyTxt.SetPackedFontColor(0xFFFF3D3D)
			allGood = False

		if pData[9] < 10000:
			self.step2_neededNoDungeonTxt.SetPackedFontColor(0xFF3DFF4D)
		else:
			self.step2_neededNoDungeonTxt.SetPackedFontColor(0xFFFF3D3D)
			allGood = False

		if pData[10] == 0:
			self.step2_neededNoOfflineShopTxt.SetPackedFontColor(0xFF3DFF4D)
		else:
			self.step2_neededNoOfflineShopTxt.SetPackedFontColor(0xFFFF3D3D)
			allGood = False
		
		if allGood:
			self.step2_packCharBtn.SetUp()
			self.step2_packCharBtn.Enable()
		else:
			self.step2_packCharBtn.Down()
			self.step2_packCharBtn.Disable()

	def OpenWindow(self):
		if len(self.playersData) == 0:
			self.step1_noPlayerTxt.Show()
			w, h = 300, 100
			for i in xrange(4):
				self.step1_playerBtns[i].Hide()
		else:
			self.step1_noPlayerTxt.Hide()
			for i in xrange(4):
				self.step1_playerBtns[i].Hide()
			w, h = 300, 77
			i = 0
			for data in self.playersData:
				self.step1_playerBtns[i].SetText("Lv. %d |cFFFFD74C%s"%(data[3], data[1]))
				self.step1_playerBtns[i].Show()
				i += 1
				h += 30
		self.step1_window.Show()
		self.step2_window.Hide()
		self.Board.SetTitleName("Wybierz postaæ")
		self.Board.SetSize(w, h)
		self.step1_window.SetSize(w-6, h-50)
		self.SetSize(w, h)
		self.SetCenterPosition()

		self.Show()
		self.SetTop()

	def Close(self):
		self.Hide()

	def OnPressEscapeKey(self):
		if self.IsShow():
			self.Close()
			return True
		return False
	
class CharTradeWindow(ui.Window):
	def __init__(self):
		ui.Window.__init__(self)

		self.tooltip = uiToolTip.ItemToolTip()
		self.tooltipSkill = uiToolTip.SkillToolTip()

		self.skillsData = {}
		self.invItemsData = {}
		self.extraInvItemsData = [{}, {}, {}, {}, {}, {}]
		self.eqItemsData = {}

		self.deckPageIndex = -1
		self.inventoryPageIndex = -1
		self.extraInventoryCatIdx = -1
		self.extraInventoryPageIndex = -1

		self.BuildWindow()

	def __del__(self):
		ui.Window.__del__(self)
	
	def BuildWindow(self):
		self.AddFlag('movable')
		self.AddFlag('float')

		self.Board = ui.BoardWithTitleBar()
		self.Board.SetParent(self)
		self.Board.SetSize(642, 680)
		self.Board.SetPosition(0, 0)
		self.Board.SetCloseEvent(ui.__mem_func__(self.Close))
		self.Board.Show()

		self.bg = ui.ImageBox()
		self.bg.AddFlag("attach")
		self.bg.SetParent(self.Board)
		self.bg.SetPosition(6, 42)
		self.bg.LoadImage("alune_img/char_trade/bg.png")
		self.bg.Show()
		
		self.charFaceImg = ui.ImageBox()
		self.charFaceImg.SetParent(self.bg)
		self.charFaceImg.SetPosition(12, 4)
		self.charFaceImg.Show()

		self.charFaceFrameImg = ui.ImageBox()
		self.charFaceFrameImg.SetParent(self.bg)
		self.charFaceFrameImg.SetPosition(12-3, 4-1)
		self.charFaceFrameImg.LoadImage("alune_img/char_trade/char_frame.png")
		self.charFaceFrameImg.Show()
		
		self.charEmpireImg = ui.ImageBox()
		self.charEmpireImg.SetParent(self.bg)
		self.charEmpireImg.SetPosition(25, 70)
		self.charEmpireImg.Show()

		self.charClassAndSkillGroupTxt = ui.TextLine()
		self.charClassAndSkillGroupTxt.SetParent(self.bg)
		self.charClassAndSkillGroupTxt.SetPosition(205, 14)
		self.charClassAndSkillGroupTxt.SetPackedFontColor(0xFFDBDBDB)
		self.charClassAndSkillGroupTxt.SetHorizontalAlignCenter()
		self.charClassAndSkillGroupTxt.Show()

		self.charLevelTxt = ui.TextLine()
		self.charLevelTxt.SetParent(self.bg)
		self.charLevelTxt.SetPosition(140, 43)
		self.charLevelTxt.SetHorizontalAlignCenter()
		self.charLevelTxt.SetPackedFontColor(0xFF7ed42a)
		self.charLevelTxt.Show()
		
		self.charGloryLevelTxt = ui.TextLine()
		self.charGloryLevelTxt.SetParent(self.bg)
		self.charGloryLevelTxt.SetPosition(230, 43)
		self.charGloryLevelTxt.SetHorizontalAlignCenter()
		self.charGloryLevelTxt.SetPackedFontColor(0xFF7cbcd9)
		self.charGloryLevelTxt.Show()

		self.charNameTxt = ui.TextLine()
		self.charNameTxt.SetParent(self.bg)
		self.charNameTxt.SetPosition(199, 69)
		self.charNameTxt.SetHorizontalAlignCenter()
		self.charNameTxt.SetPackedFontColor(0xFFdbb941)
		self.charNameTxt.Show()
		
		self.charAlignTxt = ui.TextLine()
		self.charAlignTxt.SetParent(self.bg)
		self.charAlignTxt.SetPosition(199, 93)
		self.charAlignTxt.SetHorizontalAlignCenter()
		self.charAlignTxt.SetPackedFontColor(0xFF55CDDB)
		self.charAlignTxt.Show()

		self.questCompletedTxts = {}
		for i in xrange(6):
			self.questCompletedTxts[i] = ui.TextLine()
			self.questCompletedTxts[i].SetParent(self.bg)
			self.questCompletedTxts[i].SetPosition(233, 168+30*i)
			self.questCompletedTxts[i].SetHorizontalAlignCenter()
			self.questCompletedTxts[i].SetPackedFontColor(0xFFEBE8E1)
			self.questCompletedTxts[i].Show()

		self.wndDsDeck = {}
		self.wndDsDeck[0] = ui.SlotWindow()
		self.wndDsDeck[0].SetParent(self.bg)
		self.wndDsDeck[0].SetPosition(6, 374)
		self.wndDsDeck[0].SetSize(265, 240)
		self.wndDsDeck[0].AppendSlot(DS_SLOT_START+0, 130-13, 51-43, 32, 32) #117 - 17 / 130 - 60 = 13/43
		self.wndDsDeck[0].AppendSlot(DS_SLOT_START+1, 64-13, 77-43, 32, 32)
		self.wndDsDeck[0].AppendSlot(DS_SLOT_START+2, 64-13, 210-43, 32, 32)
		self.wndDsDeck[0].AppendSlot(DS_SLOT_START+3, 130-13, 238-43, 32, 32)
		self.wndDsDeck[0].AppendSlot(DS_SLOT_START+4, 196-13, 211-43, 32, 32)
		self.wndDsDeck[0].AppendSlot(DS_SLOT_START+5, 196-13, 77-43, 32, 32)
		self.wndDsDeck[0].AppendSlot(DS_SLOT_START+6, 36-13, 145-43, 32, 32)
		self.wndDsDeck[0].AppendSlot(DS_SLOT_START+7, 224-13, 144-43, 32, 32)
		self.wndDsDeck[0].AppendSlot(DS_SLOT_START+8, 130-13, 145-43, 32, 32)
		self.wndDsDeck[0].SetOverInItemEvent(ui.__mem_func__(self.OverInDsItem))
		self.wndDsDeck[0].SetOverOutItemEvent(ui.__mem_func__(self.OnOverOutItem))
		self.wndDsDeck[0].Show()

		self.wndDsDeck[1] = ui.SlotWindow()
		self.wndDsDeck[1].SetParent(self.bg)
		self.wndDsDeck[1].SetPosition(6, 374)
		self.wndDsDeck[1].SetSize(265, 240)
		self.wndDsDeck[1].AppendSlot(DS_SLOT_START+9, 130-13, 51-43, 32, 32) #117 - 17 / 130 - 60 = 13/43
		self.wndDsDeck[1].AppendSlot(DS_SLOT_START+10, 64-13, 77-43, 32, 32)
		self.wndDsDeck[1].AppendSlot(DS_SLOT_START+11, 64-13, 210-43, 32, 32)
		self.wndDsDeck[1].AppendSlot(DS_SLOT_START+12, 130-13, 238-43, 32, 32)
		self.wndDsDeck[1].AppendSlot(DS_SLOT_START+13, 196-13, 211-43, 32, 32)
		self.wndDsDeck[1].AppendSlot(DS_SLOT_START+14, 196-13, 77-43, 32, 32)
		self.wndDsDeck[1].AppendSlot(DS_SLOT_START+15, 36-13, 145-43, 32, 32)
		self.wndDsDeck[1].AppendSlot(DS_SLOT_START+16, 224-13, 144-43, 32, 32)
		self.wndDsDeck[1].AppendSlot(DS_SLOT_START+17, 130-13, 145-43, 32, 32)
		self.wndDsDeck[1].SetOverInItemEvent(ui.__mem_func__(self.OverInDsItem))
		self.wndDsDeck[1].SetOverOutItemEvent(ui.__mem_func__(self.OnOverOutItem))
		self.wndDsDeck[1].Hide()
		
		self.dsDeckTabBtns = []
		btn = ui.RadioButton()
		btn.SetParent(self.bg)
		btn.SetUpVisual("alune_img/char_trade/ds_page1_btn_norm.png")
		btn.SetOverVisual("alune_img/char_trade/ds_page1_btn_hover.png")
		btn.SetDownVisual("alune_img/char_trade/ds_page1_btn_down.png")
		btn.SetPosition(15, 574)
		btn.SAFE_SetEvent(self.SetDeckPage, 0)
		btn.Show()
		btn.Down()
		self.dsDeckTabBtns.append(btn)
		
		btn = ui.RadioButton()
		btn.SetParent(self.bg)
		btn.SetUpVisual("alune_img/char_trade/ds_page2_btn_norm.png")
		btn.SetOverVisual("alune_img/char_trade/ds_page2_btn_hover.png")
		btn.SetDownVisual("alune_img/char_trade/ds_page2_btn_down.png")
		btn.SetPosition(230, 574)
		btn.SAFE_SetEvent(self.SetDeckPage, 1)
		btn.Show()
		self.dsDeckTabBtns.append(btn)

		self.passiveSlots = ui.GridSlotWindow()
		self.passiveSlots.SetParent(self.bg)
		self.passiveSlots.SetPosition(291, 10)
		self.passiveSlots.SetSize((32+5)*9, (32+3)*2)
		self.passiveSlots.ArrangeSlot(PASSIVE_SKILL_START_INDEX, 9, 2, 32, 32, 5, 3)
		self.passiveSlots.RefreshSlot()
		self.passiveSlots.SetSlotBaseImage("alune_img/char_trade/slot_base.png", 1.0, 1.0, 1.0, 1.0)
		self.passiveSlots.SetOverInItemEvent(ui.__mem_func__(self.OnOverInPassiveSkill))
		self.passiveSlots.SetOverOutItemEvent(ui.__mem_func__(self.OnOverOutSkill))
		self.passiveSlots.Show()

		self.extraEqCatBtns = []
		for i in xrange(5):
			btn = ui.RadioButton()
			btn.SetParent(self.bg)
			btn.SetUpVisual("alune_img/char_trade/extraeq_cat%d_btn_norm.png"%(i+1))
			btn.SetOverVisual("alune_img/char_trade/extraeq_cat%d_btn_hover.png"%(i+1))
			btn.SetDownVisual("alune_img/char_trade/extraeq_cat%d_btn_down.png"%(i+1))
			btn.SetPosition(282+34*i, 108)
			btn.SAFE_SetEvent(self.SetExtraInventoryCategory, i)
			btn.Show()
			self.extraEqCatBtns.append(btn)
		btn = ui.RadioButton()
		btn.SetParent(self.bg)
		btn.SetUpVisual("d:/ymir work/ui/eq_akademia_1.png")
		btn.SetOverVisual("d:/ymir work/ui/eq_akademia_2.png")
		btn.SetDownVisual("d:/ymir work/ui/eq_akademia_3.png")
		btn.SetPosition(293, 141)
		btn.SAFE_SetEvent(self.SetExtraInventoryCategory, 5)
		btn.Show()
		self.extraEqCatBtns.append(btn)

		self.extraEqInvTabBtns = {}
		for i in xrange(5):
			self.extraEqInvTabBtns[i] = ui.RadioButton()
			self.extraEqInvTabBtns[i].SetParent(self.bg)
			self.extraEqInvTabBtns[i].SetPosition(284 + 33*i, 170)
			self.extraEqInvTabBtns[i].SetUpVisual("alune_img/char_trade/page%d_btn_norm.png"%(i+1))
			self.extraEqInvTabBtns[i].SetOverVisual("alune_img/char_trade/page%d_btn_hover.png"%(i+1))
			self.extraEqInvTabBtns[i].SetDownVisual("alune_img/char_trade/page%d_btn_down.png"%(i+1))
			self.extraEqInvTabBtns[i].SAFE_SetEvent(self.SetExtraInventoryPage, i)
			self.extraEqInvTabBtns[i].Show()

		self.wndExtraEqInvItem = ui.GridSlotWindow()
		self.wndExtraEqInvItem.SetParent(self.bg)
		self.wndExtraEqInvItem.SetPosition(287, 195)
		self.wndExtraEqInvItem.SetSize(32*5, 32*9)
		self.wndExtraEqInvItem.ArrangeSlot(0, 5, 9, 32, 32, 0, 0)
		self.wndExtraEqInvItem.RefreshSlot()
		self.wndExtraEqInvItem.SetOverInItemEvent(ui.__mem_func__(self.OverInExtraInventoryItem))
		self.wndExtraEqInvItem.SetOverOutItemEvent(ui.__mem_func__(self.OnOverOutItem))
		self.wndExtraEqInvItem.SetSlotBaseImage("alune_img/char_trade/slot_base.png", 1.0, 1.0, 1.0, 1.0)
		self.wndExtraEqInvItem.Show()

		self.charAvTxt = ui.TextLine()
		self.charAvTxt.SetParent(self.bg)
		self.charAvTxt.SetPosition(378, 521)
		self.charAvTxt.SetHorizontalAlignCenter()
		self.charAvTxt.SetPackedFontColor(0xFFF2C4FF)
		self.charAvTxt.Show()

		self.charGayaTxt = ui.TextLine()
		self.charGayaTxt.SetParent(self.bg)
		self.charGayaTxt.SetPosition(378, 547)
		self.charGayaTxt.SetHorizontalAlignCenter()
		self.charGayaTxt.SetPackedFontColor(0xFF00BFFF)
		self.charGayaTxt.Show()

		self.charWonTxt = ui.TextLine()
		self.charWonTxt.SetParent(self.bg)
		self.charWonTxt.SetPosition(378, 573)
		self.charWonTxt.SetHorizontalAlignCenter()
		self.charWonTxt.SetPackedFontColor(0xFFDCDCDC)
		self.charWonTxt.Show()

		self.charYangTxt = ui.TextLine()
		self.charYangTxt.SetParent(self.bg)
		self.charYangTxt.SetPosition(378, 599)
		self.charYangTxt.SetHorizontalAlignCenter()
		self.charYangTxt.SetPackedFontColor(0xFFFFD700)
		self.charYangTxt.Show()

		self.wndEquip = ui.SlotWindow()
		self.wndEquip.SetParent(self.bg)
		self.wndEquip.SetPosition(464, 115)
		self.wndEquip.SetSize(155, 187)
		self.wndEquip.SetOverInItemEvent(ui.__mem_func__(self.OverInEquipItem))
		self.wndEquip.SetOverOutItemEvent(ui.__mem_func__(self.OnOverOutItem))
		self.wndEquip.Show()
		for slot in EQ_SLOTS:
			self.wndEquip.AppendSlot(slot["index"], slot["x"], slot["y"], slot["width"], slot["height"])

		self.invTabBtns = {}
		for i in xrange(5):
			self.invTabBtns[i] = ui.RadioButton()
			self.invTabBtns[i].SetParent(self.bg)
			self.invTabBtns[i].SetPosition(459 + 33*i, 307)
			self.invTabBtns[i].SetUpVisual("alune_img/char_trade/page%d_btn_norm.png"%(i+1))
			self.invTabBtns[i].SetOverVisual("alune_img/char_trade/page%d_btn_hover.png"%(i+1))
			self.invTabBtns[i].SetDownVisual("alune_img/char_trade/page%d_btn_down.png"%(i+1))
			self.invTabBtns[i].SAFE_SetEvent(self.SetInventoryPage, i)
			self.invTabBtns[i].Show()
			
		self.wndInvItem = ui.GridSlotWindow()
		self.wndInvItem.SetParent(self.bg)
		self.wndInvItem.SetPosition(462, 333)
		self.wndInvItem.SetSize(32*5, 32*9)
		self.wndInvItem.ArrangeSlot(0, 5, 9, 32, 32, 0, 0)
		self.wndInvItem.RefreshSlot()
		self.wndInvItem.SetOverInItemEvent(ui.__mem_func__(self.OverInInventoryItem))
		self.wndInvItem.SetOverOutItemEvent(ui.__mem_func__(self.OnOverOutItem))
		self.wndInvItem.SetSlotBaseImage("alune_img/char_trade/slot_base.png", 1.0, 1.0, 1.0, 1.0)
		self.wndInvItem.Show()
	
		self.costumeBtn = ui.Button()
		self.costumeBtn.SetParent(self.wndEquip)
		self.costumeBtn.SetPosition(79, 5)
		self.costumeBtn.SetUpVisual("alune_img/char_trade/costume_btn_norm.png")
		self.costumeBtn.SetOverVisual("alune_img/char_trade/costume_btn_hover.png")
		self.costumeBtn.SetDownVisual("alune_img/char_trade/costume_btn_down.png")
		self.costumeBtn.SetText("")
		self.costumeBtn.SAFE_SetEvent(self.OnClickCostumeBtn)
		self.costumeBtn.Show()
		
		self.costumeBtn.ShowToolTip = ui.safe_arg_call(self.OverInButtonB, 0)	
		self.costumeBtn.HideToolTip = ui.__mem_func__(self.OverOutButtonB)

		self.costumeWindow = ui.BoardWithTitleBar()
		self.costumeWindow.SetParent(self.bg)
		self.costumeWindow.SetSize(140, 346)
		self.costumeWindow.SetPosition(340, 32)
		self.costumeWindow.SetTitleName("Kostiumy")
		self.costumeWindow.SetCloseEvent(ui.__mem_func__(self.OnClickCostumeBtn))
		self.costumeWindow.Hide()

		self.costumeBg = ui.ImageBox()
		self.costumeBg.SetParent(self.costumeWindow)
		self.costumeBg.SetPosition(12, 42)
		self.costumeBg.LoadImage("alune_img/char_trade/alune_costume_unique.png")
		self.costumeBg.Show()

		self.wndCostumeEquip = ui.SlotWindow()
		self.wndCostumeEquip.SetParent(self.costumeBg)
		self.wndCostumeEquip.SetPosition(0, 0)
		self.wndCostumeEquip.SetSize(117, 320)
		self.wndCostumeEquip.SetOverInItemEvent(ui.__mem_func__(self.OverInEquipItem))
		self.wndCostumeEquip.SetOverOutItemEvent(ui.__mem_func__(self.OnOverOutItem))
		self.wndCostumeEquip.Show()
		for slot in COSTUME_SLOTS:
			self.wndCostumeEquip.AppendSlot(slot["index"], slot["x"], slot["y"], slot["width"], slot["height"])
			
		self.TrophyBtn = ui.Button()
		self.TrophyBtn.SetParent(self.Board)
		self.TrophyBtn.SetPosition(32, 1)
		self.TrophyBtn.SetUpVisual("alune_img/char_trade/trophy1.png")
		self.TrophyBtn.SetOverVisual("alune_img/char_trade/trophy2.png")
		self.TrophyBtn.SetDownVisual("alune_img/char_trade/trophy3.png")
		self.TrophyBtn.SetText("")
		self.TrophyBtn.SAFE_SetEvent(self.OnClickTrophyBtn)
		self.TrophyBtn.Show()
		
		self.TrophyBtn.ShowToolTip = ui.safe_arg_call(self.OverInButtonB, 1)	
		self.TrophyBtn.HideToolTip = ui.__mem_func__(self.OverOutButtonB)
		
		self.trophyWindow = ui.BoardWithTitleBar()
		self.trophyWindow.SetParent(self.bg)
		self.trophyWindow.SetSize(442, 520)
		self.trophyWindow.SetPosition(150, 32)
		self.trophyWindow.SetTitleName("Trofea Boga Smoków")
		self.trophyWindow.SetCloseEvent(ui.__mem_func__(self.OnClickTrophyBtn))
		self.trophyWindow.Hide()
		
		self.trophyBg = ui.ImageBox()
		self.trophyBg.SetParent(self.trophyWindow)
		self.trophyBg.SetPosition(7, 31)
		self.trophyBg.LoadImage("d:/ymir work/ui/gui_graphic/new_ui/trofeum.png")
		self.trophyBg.Show()

		self.wndTrophyEquip = ui.SlotWindow()
		self.wndTrophyEquip.SetParent(self.trophyBg)
		self.wndTrophyEquip.SetPosition(0, 0)
		self.wndTrophyEquip.SetSize(442, 477)
		self.wndTrophyEquip.SetOverInItemEvent(ui.__mem_func__(self.OverInEquipItem))
		self.wndTrophyEquip.SetOverOutItemEvent(ui.__mem_func__(self.OnOverOutItem))
		self.wndTrophyEquip.Show()
		for slot in TROPHY_SLOTS:
			self.wndTrophyEquip.AppendSlot(slot["index"], slot["x"], slot["y"], slot["width"], slot["height"])
			
		self.Arti1Btn = ui.Button()
		self.Arti1Btn.SetParent(self.Board)
		self.Arti1Btn.SetPosition(64, 1)
		self.Arti1Btn.SetUpVisual("alune_img/char_trade/arti1.png")
		self.Arti1Btn.SetOverVisual("alune_img/char_trade/arti2.png")
		self.Arti1Btn.SetDownVisual("alune_img/char_trade/arti3.png")
		self.Arti1Btn.SetText("")
		self.Arti1Btn.SAFE_SetEvent(self.OnClickArti1Btn)
		self.Arti1Btn.Show()
		
		self.Arti1Btn.ShowToolTip = ui.safe_arg_call(self.OverInButtonB, 2)	
		self.Arti1Btn.HideToolTip = ui.__mem_func__(self.OverOutButtonB)
		
		self.Arti1Window = ui.BoardWithTitleBar()
		self.Arti1Window.SetParent(self.bg)
		self.Arti1Window.SetSize(340, 640)
		self.Arti1Window.SetPosition(150, 5)
		self.Arti1Window.SetTitleName("Relikty Apophisa")
		self.Arti1Window.SetCloseEvent(ui.__mem_func__(self.OnClickArti1Btn))
		self.Arti1Window.Hide()
		
		self.Arti1Bg = ui.ImageBox()
		self.Arti1Bg.SetParent(self.Arti1Window)
		self.Arti1Bg.SetPosition(8, 33)
		self.Arti1Bg.LoadImage("d:/ymir work/ui/gui_graphic/artifact.png")
		self.Arti1Bg.Show()

		self.wndArti1Equip = ui.SlotWindow()
		self.wndArti1Equip.SetParent(self.Arti1Bg)
		self.wndArti1Equip.SetPosition(0, 0)
		self.wndArti1Equip.SetSize(325, 600)
		self.wndArti1Equip.SetOverInItemEvent(ui.__mem_func__(self.OverInEquipItem))
		self.wndArti1Equip.SetOverOutItemEvent(ui.__mem_func__(self.OnOverOutItem))
		self.wndArti1Equip.Show()
		for slot in ARTI1_SLOTS:
			self.wndArti1Equip.AppendSlot(slot["index"], slot["x"], slot["y"], slot["width"], slot["height"])
			
		self.Arti2Btn = ui.Button()
		self.Arti2Btn.SetParent(self.Board)
		self.Arti2Btn.SetPosition(96, 1)
		self.Arti2Btn.SetUpVisual("alune_img/char_trade/arti_red1.png")
		self.Arti2Btn.SetOverVisual("alune_img/char_trade/arti_red2.png")
		self.Arti2Btn.SetDownVisual("alune_img/char_trade/arti_red3.png")
		self.Arti2Btn.SetText("")
		self.Arti2Btn.SAFE_SetEvent(self.OnClickArti2Btn)
		self.Arti2Btn.Show()
		
		self.Arti2Btn.ShowToolTip = ui.safe_arg_call(self.OverInButtonB, 3)	
		self.Arti2Btn.HideToolTip = ui.__mem_func__(self.OverOutButtonB)
		
		self.Arti2Window = ui.BoardWithTitleBar()
		self.Arti2Window.SetParent(self.bg)
		self.Arti2Window.SetSize(462, 320)
		self.Arti2Window.SetPosition(100, 120)
		self.Arti2Window.SetTitleName("Relikty Agni")
		self.Arti2Window.SetCloseEvent(ui.__mem_func__(self.OnClickArti2Btn))
		self.Arti2Window.Hide()
		
		self.Arti2Bg = ui.ImageBox()
		self.Arti2Bg.SetParent(self.Arti2Window)
		self.Arti2Bg.SetPosition(8, 33)
		self.Arti2Bg.LoadImage("d:/ymir work/ui/artifact_fire.png")
		self.Arti2Bg.Show()

		self.wndArti2Equip = ui.SlotWindow()
		self.wndArti2Equip.SetParent(self.Arti2Bg)
		self.wndArti2Equip.SetPosition(0, 0)
		self.wndArti2Equip.SetSize(445, 277)
		self.wndArti2Equip.SetOverInItemEvent(ui.__mem_func__(self.OverInEquipItem))
		self.wndArti2Equip.SetOverOutItemEvent(ui.__mem_func__(self.OnOverOutItem))
		self.wndArti2Equip.Show()
		for slot in ARTI2_SLOTS:
			self.wndArti2Equip.AppendSlot(slot["index"], slot["x"], slot["y"], slot["width"], slot["height"])
			
		self.Arti3Btn = ui.Button()
		self.Arti3Btn.SetParent(self.Board)
		self.Arti3Btn.SetPosition(96+32, 1)
		self.Arti3Btn.SetUpVisual("alune_img/char_trade/arti_p1.png")
		self.Arti3Btn.SetOverVisual("alune_img/char_trade/arti_p2.png")
		self.Arti3Btn.SetDownVisual("alune_img/char_trade/arti_p3.png")
		self.Arti3Btn.SetText("")
		self.Arti3Btn.SAFE_SetEvent(self.OnClickArti3Btn)
		self.Arti3Btn.Show()
		
		self.Arti3Btn.ShowToolTip = ui.safe_arg_call(self.OverInButtonB, 6)	
		self.Arti3Btn.HideToolTip = ui.__mem_func__(self.OverOutButtonB)
			
		self.Arti3Window = ui.BoardWithTitleBar()
		self.Arti3Window.SetParent(self.bg)
		self.Arti3Window.SetSize(634+15, 397+45)
		self.Arti3Window.SetPosition(-10, 50)
		self.Arti3Window.SetTitleName("Relikty Pyraestys")
		self.Arti3Window.SetCloseEvent(ui.__mem_func__(self.OnClickArti3Btn))
		self.Arti3Window.Hide()
			
		self.Arti3Bg = ui.ImageBox()
		self.Arti3Bg.SetParent(self.Arti3Window)
		self.Arti3Bg.SetPosition(8, 33)
		self.Arti3Bg.LoadImage("d:/ymir work/ui/artifact_pyra.png")
		self.Arti3Bg.Show()

		self.wndArti3Equip = ui.SlotWindow()
		self.wndArti3Equip.SetParent(self.Arti3Bg)
		self.wndArti3Equip.SetPosition(0, 0)
		self.wndArti3Equip.SetSize(634+15, 397+45)
		self.wndArti3Equip.SetOverInItemEvent(ui.__mem_func__(self.OverInEquipItem))
		self.wndArti3Equip.SetOverOutItemEvent(ui.__mem_func__(self.OnOverOutItem))
		self.wndArti3Equip.Show()
		for slot in ARTI3_SLOTS:
			self.wndArti3Equip.AppendSlot(slot["index"], slot["x"], slot["y"], slot["width"], slot["height"])
			
		self.SymbolBtn = ui.Button()
		self.SymbolBtn.SetParent(self.Board)
		self.SymbolBtn.SetPosition(128+32, 1)
		self.SymbolBtn.SetUpVisual("alune_img/char_trade/symbol1.png")
		self.SymbolBtn.SetOverVisual("alune_img/char_trade/symbol2.png")
		self.SymbolBtn.SetDownVisual("alune_img/char_trade/symbol3.png")
		self.SymbolBtn.SetText("")
		self.SymbolBtn.SAFE_SetEvent(self.OnClickSymbolBtn)
		self.SymbolBtn.Show()
		
		self.SymbolBtn.ShowToolTip = ui.safe_arg_call(self.OverInButtonB, 4)	
		self.SymbolBtn.HideToolTip = ui.__mem_func__(self.OverOutButtonB)
		
		self.SymbolWindow = ui.BoardWithTitleBar()
		self.SymbolWindow.SetParent(self.bg)
		self.SymbolWindow.SetSize(280, 285)
		self.SymbolWindow.SetPosition(150, 150)
		self.SymbolWindow.SetTitleName("Symbole Zen")
		self.SymbolWindow.SetCloseEvent(ui.__mem_func__(self.OnClickSymbolBtn))
		self.SymbolWindow.Hide()
		
		self.SymbolBg = ui.ImageBox()
		self.SymbolBg.SetParent(self.SymbolWindow)
		self.SymbolBg.SetPosition(8, 33)
		self.SymbolBg.LoadImage("d:/ymir work/ui/gui_graphic/new_ui/symbol_window.png")
		self.SymbolBg.Show()

		self.wndSymbolEquip = ui.SlotWindow()
		self.wndSymbolEquip.SetParent(self.SymbolBg)
		self.wndSymbolEquip.SetPosition(0, 0)
		self.wndSymbolEquip.SetSize(266, 239)
		self.wndSymbolEquip.SetOverInItemEvent(ui.__mem_func__(self.OverInEquipItem))
		self.wndSymbolEquip.SetOverOutItemEvent(ui.__mem_func__(self.OnOverOutItem))
		self.wndSymbolEquip.Show()
		for slot in SYMBOL_SLOTS:
			self.wndSymbolEquip.AppendSlot(slot["index"], slot["x"], slot["y"], slot["width"], slot["height"])
			
		self.FishBtn = ui.Button()
		self.FishBtn.SetParent(self.Board)
		self.FishBtn.SetPosition(160+32, 1)
		self.FishBtn.SetUpVisual("alune_img/char_trade/fish1.png")
		self.FishBtn.SetOverVisual("alune_img/char_trade/fish2.png")
		self.FishBtn.SetDownVisual("alune_img/char_trade/fish3.png")
		self.FishBtn.SetText("")
		self.FishBtn.SAFE_SetEvent(self.OnClickFishBtn)
		self.FishBtn.Show()
		
		self.FishBtn.ShowToolTip = ui.safe_arg_call(self.OverInButtonB, 5)	
		self.FishBtn.HideToolTip = ui.__mem_func__(self.OverOutButtonB)
		
		self.FishWindow = ui.BoardWithTitleBar()
		self.FishWindow.SetParent(self.bg)
		self.FishWindow.SetSize(217, 260)
		self.FishWindow.SetPosition(200, 150)
		self.FishWindow.SetTitleName("£owienie / Górnictwo")
		self.FishWindow.SetCloseEvent(ui.__mem_func__(self.OnClickFishBtn))
		self.FishWindow.Hide()
		
		self.FishBg = ui.ImageBox()
		self.FishBg.SetParent(self.FishWindow)
		self.FishBg.SetPosition(8, 33)
		self.FishBg.LoadImage("d:/ymir work/ui/gui_graphic/new_ui/fish_gui.tga")
		self.FishBg.Show()

		self.wndFishEquip = ui.SlotWindow()
		self.wndFishEquip.SetParent(self.FishBg)
		self.wndFishEquip.SetPosition(0, 0)
		self.wndFishEquip.SetSize(200, 250)
		self.wndFishEquip.SetOverInItemEvent(ui.__mem_func__(self.OverInEquipItem))
		self.wndFishEquip.SetOverOutItemEvent(ui.__mem_func__(self.OnOverOutItem))
		self.wndFishEquip.Show()
		for slot in FISH_SLOTS:
			self.wndFishEquip.AppendSlot(slot["index"], slot["x"], slot["y"], slot["width"], slot["height"])
			
		self.toolTipButton2 = uiToolTip.ToolTip()
		self.toolTipButton2.Hide()

		self.SetDeckPage(0)
		self.SetExtraInventoryCategory(0)
		self.SetExtraInventoryPage(0)
		self.SetInventoryPage(0)
		
		self.SetSize(self.Board.GetWidth(), self.Board.GetHeight())
		self.SetCenterPosition()
		self.Hide()
		
	def OverInButtonB(self, arg):
		if arg == 0:
			self.toolTipButton2.ClearToolTip()
			self.toolTipButton2.AppendTextLine("Kostiumy", 0xff56989e)
		if arg == 1:
			self.toolTipButton2.ClearToolTip()
			self.toolTipButton2.AppendTextLine("Trofea Boga Smoków", 0xff56989e)
		elif arg == 2:
			self.toolTipButton2.ClearToolTip()
			self.toolTipButton2.AppendTextLine("Relikty Apophisa", 0xff56989e)
		elif arg == 3:
			self.toolTipButton2.ClearToolTip()
			self.toolTipButton2.AppendTextLine("Relikty Agni", 0xff56989e)
		elif arg == 4:
			self.toolTipButton2.ClearToolTip()
			self.toolTipButton2.AppendTextLine("Symbole Zen", 0xff56989e)
		elif arg == 5:
			self.toolTipButton2.ClearToolTip()
			self.toolTipButton2.AppendTextLine("£owienie / Górnictwo", 0xff56989e)
		elif arg == 6:
			self.toolTipButton2.ClearToolTip()
			self.toolTipButton2.AppendTextLine("Relikty Pyraestys", 0xff56989e)
		self.toolTipButton2.Show()
		
	def OverOutButtonB(self):
		self.toolTipButton2.Hide()

	def OnClickCostumeBtn(self):
		if self.trophyWindow.IsShow():
			self.trophyWindow.Hide()
		if self.Arti1Window.IsShow():
			self.Arti1Window.Hide()
		if self.Arti2Window.IsShow():
			self.Arti2Window.Hide()
		if self.Arti3Window.IsShow():
			self.Arti3Window.Hide()
		if self.SymbolWindow.IsShow():
			self.SymbolWindow.Hide()
		if self.FishWindow.IsShow():
			self.FishWindow.Hide()
	
		if self.costumeWindow.IsShow():
			self.costumeWindow.Hide()
		else:
			self.costumeWindow.Show()
			for slot in COSTUME_SLOTS:
				self.wndCostumeEquip.ClearSlot(slot["index"])
				if self.eqItemsData.has_key(slot["index"]):
					self.wndCostumeEquip.SetItemSlot(slot["index"], self.eqItemsData[slot["index"]][0], 0)

	def OnClickTrophyBtn(self):
		if self.costumeWindow.IsShow():
			self.costumeWindow.Hide()
		if self.Arti1Window.IsShow():
			self.Arti1Window.Hide()
		if self.Arti2Window.IsShow():
			self.Arti2Window.Hide()
		if self.Arti3Window.IsShow():
			self.Arti3Window.Hide()
		if self.SymbolWindow.IsShow():
			self.SymbolWindow.Hide()
		if self.FishWindow.IsShow():
			self.FishWindow.Hide()
	
		if self.trophyWindow.IsShow():
			self.trophyWindow.Hide()
		else:
			self.trophyWindow.Show()
			for slot in TROPHY_SLOTS:
				self.wndTrophyEquip.ClearSlot(slot["index"])
				if self.eqItemsData.has_key(slot["index"]):
					self.wndTrophyEquip.SetItemSlot(slot["index"], self.eqItemsData[slot["index"]][0], 0)
					
	def OnClickArti1Btn(self):
		if self.costumeWindow.IsShow():
			self.costumeWindow.Hide()
		if self.trophyWindow.IsShow():
			self.trophyWindow.Hide()
		if self.Arti2Window.IsShow():
			self.Arti2Window.Hide()
		if self.Arti3Window.IsShow():
			self.Arti3Window.Hide()
		if self.SymbolWindow.IsShow():
			self.SymbolWindow.Hide()
		if self.FishWindow.IsShow():
			self.FishWindow.Hide()

		if self.Arti1Window.IsShow():
			self.Arti1Window.Hide()
		else:
			self.Arti1Window.Show()
			for slot in ARTI1_SLOTS:
				self.wndArti1Equip.ClearSlot(slot["index"])
				if self.eqItemsData.has_key(slot["index"]):
					self.wndArti1Equip.SetItemSlot(slot["index"], self.eqItemsData[slot["index"]][0], 0)

	def OnClickArti2Btn(self):
		if self.costumeWindow.IsShow():
			self.costumeWindow.Hide()
		if self.trophyWindow.IsShow():
			self.trophyWindow.Hide()
		if self.Arti1Window.IsShow():
			self.Arti1Window.Hide()
		if self.Arti3Window.IsShow():
			self.Arti3Window.Hide()
		if self.SymbolWindow.IsShow():
			self.SymbolWindow.Hide()
		if self.FishWindow.IsShow():
			self.FishWindow.Hide()
	
		if self.Arti2Window.IsShow():
			self.Arti2Window.Hide()
		else:
			self.Arti2Window.Show()
			for slot in ARTI2_SLOTS:
				self.wndArti2Equip.ClearSlot(slot["index"])
				if self.eqItemsData.has_key(slot["index"]):
					self.wndArti2Equip.SetItemSlot(slot["index"], self.eqItemsData[slot["index"]][0], 0)
					
	def OnClickArti3Btn(self):
		if self.costumeWindow.IsShow():
			self.costumeWindow.Hide()
		if self.trophyWindow.IsShow():
			self.trophyWindow.Hide()
		if self.Arti1Window.IsShow():
			self.Arti1Window.Hide()
		if self.Arti2Window.IsShow():
			self.Arti2Window.Hide()
		if self.SymbolWindow.IsShow():
			self.SymbolWindow.Hide()
		if self.FishWindow.IsShow():
			self.FishWindow.Hide()
	
		if self.Arti3Window.IsShow():
			self.Arti3Window.Hide()
		else:
			self.Arti3Window.Show()
			for slot in ARTI3_SLOTS:
				self.wndArti3Equip.ClearSlot(slot["index"])
				if self.eqItemsData.has_key(slot["index"]):
					self.wndArti3Equip.SetItemSlot(slot["index"], self.eqItemsData[slot["index"]][0], 0)

	def OnClickSymbolBtn(self):
		if self.costumeWindow.IsShow():
			self.costumeWindow.Hide()
		if self.trophyWindow.IsShow():
			self.trophyWindow.Hide()
		if self.Arti1Window.IsShow():
			self.Arti1Window.Hide()
		if self.Arti2Window.IsShow():
			self.Arti2Window.Hide()
		if self.Arti3Window.IsShow():
			self.Arti3Window.Hide()
		if self.FishWindow.IsShow():
			self.FishWindow.Hide()

		if self.SymbolWindow.IsShow():
			self.SymbolWindow.Hide()
		else:
			self.SymbolWindow.Show()
			for slot in SYMBOL_SLOTS:
				self.wndSymbolEquip.ClearSlot(slot["index"])
				if self.eqItemsData.has_key(slot["index"]):
					self.wndSymbolEquip.SetItemSlot(slot["index"], self.eqItemsData[slot["index"]][0], 0)
					
	def OnClickFishBtn(self):
		if self.costumeWindow.IsShow():
			self.costumeWindow.Hide()
		if self.trophyWindow.IsShow():
			self.trophyWindow.Hide()
		if self.Arti1Window.IsShow():
			self.Arti1Window.Hide()
		if self.Arti2Window.IsShow():
			self.Arti2Window.Hide()
		if self.Arti3Window.IsShow():
			self.Arti3Window.Hide()
		if self.SymbolWindow.IsShow():
			self.SymbolWindow.Hide()

		if self.FishWindow.IsShow():
			self.FishWindow.Hide()
		else:
			self.FishWindow.Show()
			for slot in FISH_SLOTS:
				self.wndFishEquip.ClearSlot(slot["index"])
				if self.eqItemsData.has_key(slot["index"]):
					self.wndFishEquip.SetItemSlot(slot["index"], self.eqItemsData[slot["index"]][0], 0)

	def SetDeckPage(self, page):
		if page == self.deckPageIndex:
			return

		self.deckPageIndex = page
		self.dsDeckTabBtns[page].Down()
		self.wndDsDeck[page].Show()
		self.dsDeckTabBtns[(page+1)%2].SetUp()
		self.wndDsDeck[(page+1)%2].Hide()

	def SetExtraInventoryCategory(self, catIdx):
		self.extraInventoryCatIdx = catIdx

		for i in xrange(6):
			if i != catIdx:
				self.extraEqCatBtns[i].SetUp()
		self.extraEqCatBtns[catIdx].Down()

		if self.extraInventoryPageIndex != -1:
			slot = self.extraInventoryPageIndex*player.INVENTORY_PAGE_SIZE
			for i in xrange(player.INVENTORY_PAGE_SIZE):
				self.wndExtraEqInvItem.ClearSlot(i)
				if self.extraInvItemsData[self.extraInventoryCatIdx].has_key(slot):
					self.wndExtraEqInvItem.SetItemSlot(i, self.extraInvItemsData[self.extraInventoryCatIdx][slot][0], 0 if self.extraInvItemsData[self.extraInventoryCatIdx][slot][1] == 1 else self.extraInvItemsData[self.extraInventoryCatIdx][slot][1])

				slot += 1

	def SetExtraInventoryPage(self, page):
		self.extraInventoryPageIndex = page

		for i in xrange(5):
			if i != page:
				self.extraEqInvTabBtns[i].SetUp()
		self.extraEqInvTabBtns[page].Down()

		slot = page*player.INVENTORY_PAGE_SIZE
		for i in xrange(player.INVENTORY_PAGE_SIZE):
			self.wndExtraEqInvItem.ClearSlot(i)
			if self.extraInvItemsData[self.extraInventoryCatIdx].has_key(slot):
				self.wndExtraEqInvItem.SetItemSlot(i, self.extraInvItemsData[self.extraInventoryCatIdx][slot][0], 0 if self.extraInvItemsData[self.extraInventoryCatIdx][slot][1] == 1 else self.extraInvItemsData[self.extraInventoryCatIdx][slot][1])

			slot += 1
	
	def SetInventoryPage(self, page):
		self.inventoryPageIndex = page

		for i in xrange(player.INVENTORY_PAGE_COUNT):
			if i != page:
				self.invTabBtns[i].SetUp()
		self.invTabBtns[page].Down()

		slot = page*player.INVENTORY_PAGE_SIZE
		for i in xrange(player.INVENTORY_PAGE_SIZE):
			self.wndInvItem.ClearSlot(i)
			if self.invItemsData.has_key(slot):
				self.wndInvItem.SetItemSlot(i, self.invItemsData[slot][0], 0 if self.invItemsData[slot][1] == 1 else self.invItemsData[slot][1])

			slot += 1
	
	def LoadBaseInfo(self, pid, name, race, skillGroup, level, gloryLevel, align, master, gold, won, gaya, avPoints, m1cc, m2cc, m3cc, m4cc, m5cc, m6cc):
		if self.costumeWindow.IsShow():
			self.costumeWindow.Hide()

		self.skillsData = {}
		self.invItemsData = {}
		self.extraInvItemsData = [{}, {}, {}, {}, {}, {}]
		self.eqItemsData = {}
		
		self.wndDsDeck[0].ClearSlot(DS_SLOT_START+0)
		self.wndDsDeck[0].ClearSlot(DS_SLOT_START+1)
		self.wndDsDeck[0].ClearSlot(DS_SLOT_START+2)
		self.wndDsDeck[0].ClearSlot(DS_SLOT_START+3)
		self.wndDsDeck[0].ClearSlot(DS_SLOT_START+4)
		self.wndDsDeck[0].ClearSlot(DS_SLOT_START+5)
		self.wndDsDeck[0].ClearSlot(DS_SLOT_START+6)
		self.wndDsDeck[0].ClearSlot(DS_SLOT_START+7)
		self.wndDsDeck[0].ClearSlot(DS_SLOT_START+9)

		self.wndDsDeck[1].ClearSlot(DS_SLOT_START+10)
		self.wndDsDeck[1].ClearSlot(DS_SLOT_START+11)
		self.wndDsDeck[1].ClearSlot(DS_SLOT_START+12)
		self.wndDsDeck[1].ClearSlot(DS_SLOT_START+13)
		self.wndDsDeck[1].ClearSlot(DS_SLOT_START+14)
		self.wndDsDeck[1].ClearSlot(DS_SLOT_START+15)
		self.wndDsDeck[1].ClearSlot(DS_SLOT_START+16)
		self.wndDsDeck[1].ClearSlot(DS_SLOT_START+17)
		
		for slot in EQ_SLOTS:
			self.wndEquip.ClearSlot(slot["index"])
		for slot in COSTUME_SLOTS:
			self.wndCostumeEquip.ClearSlot(slot["index"])
		for slot in TROPHY_SLOTS:
			self.wndTrophyEquip.ClearSlot(slot["index"])	
		for slot in ARTI1_SLOTS:
			self.wndArti1Equip.ClearSlot(slot["index"])	
		for slot in ARTI2_SLOTS:
			self.wndArti2Equip.ClearSlot(slot["index"])
		for slot in ARTI3_SLOTS:
			self.wndArti3Equip.ClearSlot(slot["index"])
		for slot in SYMBOL_SLOTS:
			self.wndSymbolEquip.ClearSlot(slot["index"])
		for slot in FISH_SLOTS:
			self.wndFishEquip.ClearSlot(slot["index"])		

		for i in xrange(len(PASSIVE_SKILL_INDEX_DICT)):
			self.passiveSlots.ClearSlot(PASSIVE_SKILL_START_INDEX+i)
			self.passiveSlots.SetSkillSlotNew(PASSIVE_SKILL_START_INDEX+i, PASSIVE_SKILL_INDEX_DICT[i], 0, 0)

		self.race = race
		self.skillGroup = skillGroup
		self.job = chr.RaceToJob(race)
		
		self.Board.SetTitleName("Skrzynia z postaci¹ |cffecbe47(ID: %d)|h|r"%pid)
		self.charFaceImg.LoadImage(FACE_IMAGE_DICT[race])
		self.charNameTxt.SetText(name)
		empire = net.GetMainActorEmpire()
		self.charEmpireImg.LoadImage("alune_img/char_trade/empire_flag_%d.png"%empire)
		self.charLevelTxt.SetText("%d"%level)
		self.charGloryLevelTxt.SetText("%d"%gloryLevel)
		self.charClassAndSkillGroupTxt.SetText("%s - %s"%(JOB_NAME[self.job], SKILL_GROUP_NAME_DICT[self.job][skillGroup]))

		self.questCompletedTxts[0].SetText("%d |cFF90DBC4/ 30"%m1cc)
		self.questCompletedTxts[1].SetText("%d |cFF90DBC4/ 30"%m2cc)
		self.questCompletedTxts[2].SetText("%d |cFF90DBC4/ 19"%m3cc)
		self.questCompletedTxts[3].SetText("%d |cFF90DBC4/ 23"%m4cc)
		self.questCompletedTxts[4].SetText("%d |cFF90DBC4/ 19"%m5cc)
		self.questCompletedTxts[5].SetText("%d |cFF90DBC4/ 20"%m6cc)
		
		COLOR_DICT = {	0 : colorInfo.TITLE_RGB_GOOD_NEW1,
						1 : colorInfo.TITLE_RGB_GOOD_NEW2,
						2 : colorInfo.TITLE_RGB_GOOD_NEW3,
						3 : colorInfo.TITLE_RGB_GOOD_NEW4,
						4 : colorInfo.TITLE_RGB_GOOD_NEW5,
						5 : colorInfo.TITLE_RGB_GOOD_NEW6,
						6 : colorInfo.TITLE_RGB_GOOD_NEW7,
						7 : colorInfo.TITLE_RGB_GOOD_0,
						8 : colorInfo.TITLE_RGB_GOOD_1,
						9 : colorInfo.TITLE_RGB_GOOD_2,
						10 : colorInfo.TITLE_RGB_GOOD_3,
						11 : colorInfo.TITLE_RGB_GOOD_4,
						12 : colorInfo.TITLE_RGB_GOOD_5,
						13 : colorInfo.TITLE_RGB_GOOD_6,
						14 : colorInfo.TITLE_RGB_GOOD_7,
						15 : colorInfo.TITLE_RGB_GOOD_8,
						16 : colorInfo.TITLE_RGB_GOOD_9,
						17 : colorInfo.TITLE_RGB_NORMAL,
						18 : colorInfo.TITLE_RGB_EVIL_1,
						19 : colorInfo.TITLE_RGB_EVIL_2,
						20 : colorInfo.TITLE_RGB_EVIL_3,
						21 : colorInfo.TITLE_RGB_EVIL_4, }
		colorList = COLOR_DICT.get(GetAlignmentGrade(align), colorInfo.TITLE_RGB_NORMAL)
		gradeColor = ui.GenerateColor(colorList[0], colorList[1], colorList[2])
		
		NEW_ALIGN_COLOR = {
			0: colorInfo.TITLE_RGB_NORMAL,
			1: colorInfo.TITLE_MASTER_ALIGN_1,
			2: colorInfo.TITLE_MASTER_ALIGN_2,
			3: colorInfo.TITLE_MASTER_ALIGN_3,
			4: colorInfo.TITLE_MASTER_ALIGN_4,
			5: colorInfo.TITLE_MASTER_ALIGN_5,
			6: colorInfo.TITLE_MASTER_ALIGN_5,
			7: colorInfo.TITLE_MASTER_ALIGN_5,
			8: colorInfo.TITLE_MASTER_ALIGN_5,
			9: colorInfo.TITLE_MASTER_ALIGN_5,
			10: colorInfo.TITLE_MASTER_ALIGN_6,
			11: colorInfo.TITLE_MASTER_ALIGN_7,
			12: colorInfo.TITLE_MASTER_ALIGN_7,
			13: colorInfo.TITLE_MASTER_ALIGN_7,
			14: colorInfo.TITLE_MASTER_ALIGN_7,
			15: colorInfo.TITLE_MASTER_ALIGN_7,
		}

		colorList_new_align = NEW_ALIGN_COLOR.get(GetMasterGrade(master), colorInfo.TITLE_RGB_NORMAL)
		gradeColorNewAlign = ui.GenerateColor(colorList_new_align[0], colorList_new_align[1], colorList_new_align[2])

		MASTER_NAME_MAX = [
			localeInfo.MASTER_ALIGN_1,
			localeInfo.MASTER_ALIGN_1,
			localeInfo.MASTER_ALIGN_2,
			localeInfo.MASTER_ALIGN_3,
			localeInfo.MASTER_ALIGN_4,
			localeInfo.MASTER_ALIGN_5,
			localeInfo.MASTER_ALIGN_6,
			localeInfo.MASTER_ALIGN_7,
			localeInfo.MASTER_ALIGN_8,
			localeInfo.MASTER_ALIGN_9,
			localeInfo.MASTER_ALIGN_10,
			localeInfo.MASTER_ALIGN_11,
			localeInfo.MASTER_ALIGN_12,
			localeInfo.MASTER_ALIGN_13,
			localeInfo.MASTER_ALIGN_14,
			localeInfo.MASTER_ALIGN_15,
		]

		if master > 9999:
			self.charAlignTxt.SetText("%s" % (MASTER_NAME_MAX[GetMasterGrade(master)]))
			self.charAlignTxt.SetPackedFontColor(gradeColorNewAlign)
		else:
			self.charAlignTxt.SetText("%s"%(localeInfo.TITLE_NAME_LIST[GetAlignmentGrade(align)]))
			self.charAlignTxt.SetPackedFontColor(gradeColor)
		
		self.charAvTxt.SetText("%s"%localeInfo.NumberToMoneyStringUnit(avPoints))
		self.charGayaTxt.SetText("%s"%localeInfo.NumberToMoneyStringUnit(gaya))
		self.charWonTxt.SetText("%s"%localeInfo.NumberToMoneyStringUnit(won))
		self.charYangTxt.SetText("%s"%localeInfo.NumberToMoneyStringUnit(gold))

		self.SetDeckPage(0)
		self.SetInventoryPage(0)
	
		self.Show()
		self.SetTop()
		self.SetCenterPosition()

	def LoadSkillLevel(self, skillVnum, skillLevel):
		if skill.GetSkillType(skillVnum) == skill.SKILL_TYPE_SUPPORT:
			for i in xrange(len(PASSIVE_SKILL_INDEX_DICT)):
				if PASSIVE_SKILL_INDEX_DICT[i] == skillVnum:
					skillGrade = GetSkillGrade(skillLevel)
					if skillGrade != 0:
						skillLevel -= 10*skillGrade + 9
					self.skillsData[skillVnum] = (skillGrade, skillLevel)
					self.passiveSlots.SetSkillSlotNew(PASSIVE_SKILL_START_INDEX+i, skillVnum, skillGrade, skillLevel)
					self.passiveSlots.SetSlotCountNew(PASSIVE_SKILL_START_INDEX+i, skillGrade, skillLevel)
					
					return

	def LoadItemData(self, windowType, cell, vnum, count, sockets, attrs):
		if windowType == player.EQUIPMENT:
			self.eqItemsData[cell] = (vnum, count, sockets, attrs)
			if cell >= DS_SLOT_START and cell < DS_SLOT_START_DECK2:
				self.wndDsDeck[0].SetItemSlot(cell, vnum, 0)
			elif cell >= DS_SLOT_START_DECK2 and cell <= DS_SLOT_END:
				self.wndDsDeck[1].SetItemSlot(cell, vnum, 0)
			else:
				self.wndEquip.SetItemSlot(cell, vnum, 0)
		elif windowType == player.SPECIAL_UPGRADE_INVENTORY:
			self.extraInvItemsData[0][cell] = (vnum, count, sockets, attrs)
			if self.extraInventoryCatIdx == 0:
				pageSlotStart = self.extraInventoryPageIndex*player.INVENTORY_PAGE_SIZE
				if cell >= pageSlotStart and cell < (self.extraInventoryPageIndex+1)*player.INVENTORY_PAGE_SIZE:
					self.wndExtraEqInvItem.ClearSlot(cell-pageSlotStart)
					self.wndExtraEqInvItem.SetItemSlot(cell-pageSlotStart, vnum, 0 if count == 1 else count)
		elif windowType == player.SPECIAL_PASS_INVENTORY:
			self.extraInvItemsData[1][cell] = (vnum, count, sockets, attrs)
			if self.extraInventoryCatIdx == 1:
				pageSlotStart = self.extraInventoryPageIndex*player.INVENTORY_PAGE_SIZE
				if cell >= pageSlotStart and cell < (self.extraInventoryPageIndex+1)*player.INVENTORY_PAGE_SIZE:
					self.wndExtraEqInvItem.ClearSlot(cell-pageSlotStart)
					self.wndExtraEqInvItem.SetItemSlot(cell-pageSlotStart, vnum, 0 if count == 1 else count)
		elif windowType == player.SPECIAL_POTION_INVENTORY:
			self.extraInvItemsData[2][cell] = (vnum, count, sockets, attrs)
			if self.extraInventoryCatIdx == 2:
				pageSlotStart = self.extraInventoryPageIndex*player.INVENTORY_PAGE_SIZE
				if cell >= pageSlotStart and cell < (self.extraInventoryPageIndex+1)*player.INVENTORY_PAGE_SIZE:
					self.wndExtraEqInvItem.ClearSlot(cell-pageSlotStart)
					self.wndExtraEqInvItem.SetItemSlot(cell-pageSlotStart, vnum, 0 if count == 1 else count)
		elif windowType == player.SPECIAL_BOOK_INVENTORY:
			self.extraInvItemsData[3][cell] = (vnum, count, sockets, attrs)
			if self.extraInventoryCatIdx == 3:
				pageSlotStart = self.extraInventoryPageIndex*player.INVENTORY_PAGE_SIZE
				if cell >= pageSlotStart and cell < (self.extraInventoryPageIndex+1)*player.INVENTORY_PAGE_SIZE:
					self.wndExtraEqInvItem.ClearSlot(cell-pageSlotStart)
					self.wndExtraEqInvItem.SetItemSlot(cell-pageSlotStart, vnum, 0 if count == 1 else count)
		elif windowType == player.SPECIAL_OTHERS_INVENTORY:
			self.extraInvItemsData[4][cell] = (vnum, count, sockets, attrs)
			if self.extraInventoryCatIdx == 4:
				pageSlotStart = self.extraInventoryPageIndex*player.INVENTORY_PAGE_SIZE
				if cell >= pageSlotStart and cell < (self.extraInventoryPageIndex+1)*player.INVENTORY_PAGE_SIZE:
					self.wndExtraEqInvItem.ClearSlot(cell-pageSlotStart)
					self.wndExtraEqInvItem.SetItemSlot(cell-pageSlotStart, vnum, 0 if count == 1 else count)
		elif windowType == player.SPECIAL_ACADEMY_INVENTORY:
			self.extraInvItemsData[5][cell] = (vnum, count, sockets, attrs)
			if self.extraInventoryCatIdx == 5:
				pageSlotStart = self.extraInventoryPageIndex*player.INVENTORY_PAGE_SIZE
				if cell >= pageSlotStart and cell < (self.extraInventoryPageIndex+1)*player.INVENTORY_PAGE_SIZE:
					self.wndExtraEqInvItem.ClearSlot(cell-pageSlotStart)
					self.wndExtraEqInvItem.SetItemSlot(cell-pageSlotStart, vnum, 0 if count == 1 else count)
		else:
			self.invItemsData[cell] = (vnum, count, sockets, attrs)
			pageSlotStart = self.inventoryPageIndex*player.INVENTORY_PAGE_SIZE
			if cell >= pageSlotStart and cell < (self.inventoryPageIndex+1)*player.INVENTORY_PAGE_SIZE:
				self.wndInvItem.ClearSlot(cell-pageSlotStart)
				self.wndInvItem.SetItemSlot(cell-pageSlotStart, vnum, 0 if count == 1 else count)

	def OnOverInPassiveSkill(self, slotNumber):
		self.tooltipSkill.SetSkillOnlyName(slotNumber, PASSIVE_SKILL_INDEX_DICT[slotNumber-PASSIVE_SKILL_START_INDEX], 0)

	def OnOverOutSkill(self):
		self.tooltipSkill.HideToolTip()

	def OverInDsItem(self, slotNumber):
		self.tooltip.ClearToolTip()

		metinSlot = [self.eqItemsData[slotNumber][2][i] for i in xrange(player.METIN_SOCKET_MAX_NUM)]
		attrSlot = [(self.eqItemsData[slotNumber][3][i*2],self.eqItemsData[slotNumber][3][i*2+1]) for i in xrange(player.ATTRIBUTE_SLOT_MAX_NUM)]

		self.tooltip.AddItemData(self.eqItemsData[slotNumber][0], metinSlot, attrSlot)

	def OverInEquipItem(self, slotNumber):
		self.tooltip.ClearToolTip()

		metinSlot = [self.eqItemsData[slotNumber][2][i] for i in xrange(player.METIN_SOCKET_MAX_NUM)]
		attrSlot = [(self.eqItemsData[slotNumber][3][i*2], self.eqItemsData[slotNumber][3][i*2+1]) for i in xrange(player.ATTRIBUTE_SLOT_MAX_NUM)]

		self.tooltip.AddItemData(self.eqItemsData[slotNumber][0], metinSlot, attrSlot)

	def OverInInventoryItem(self, slotNumber):
		cell = slotNumber + self.inventoryPageIndex*player.INVENTORY_PAGE_SIZE
		self.tooltip.ClearToolTip()

		metinSlot = [self.invItemsData[cell][2][i] for i in xrange(player.METIN_SOCKET_MAX_NUM)]
		attrSlot = [(self.invItemsData[cell][3][i*2],self.invItemsData[cell][3][i*2+1]) for i in xrange(player.ATTRIBUTE_SLOT_MAX_NUM)]

		self.tooltip.AddItemData(self.invItemsData[cell][0], metinSlot, attrSlot)

	def OverInExtraInventoryItem(self, slotNumber):
		cell = slotNumber + self.extraInventoryPageIndex*player.INVENTORY_PAGE_SIZE
		self.tooltip.ClearToolTip()

		metinSlot = [self.extraInvItemsData[self.extraInventoryCatIdx][cell][2][i] for i in xrange(player.METIN_SOCKET_MAX_NUM)]
		attrSlot = [(self.extraInvItemsData[self.extraInventoryCatIdx][cell][3][i*2],self.extraInvItemsData[self.extraInventoryCatIdx][cell][3][i*2+1]) for i in xrange(player.ATTRIBUTE_SLOT_MAX_NUM)]

		self.tooltip.AddItemData(self.extraInvItemsData[self.extraInventoryCatIdx][cell][0], metinSlot, attrSlot)

	def OnOverOutItem(self):
		self.tooltip.HideToolTip()

	def OpenWindow(self):
		self.Show()
		self.SetTop()

	def Close(self):
		self.Hide()

	def OnPressEscapeKey(self):
		if self.IsShow():
			self.Close()
			return True
		return False
