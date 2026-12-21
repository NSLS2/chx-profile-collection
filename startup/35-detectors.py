from ophyd import (Device, Component as Cpt, EpicsSignalRO, EpicsSignal)

class XBpmFeedbackEnable(Device):
    x = Cpt(EpicsSignal, 'Fdbk:AEn-SP')
    y = Cpt(EpicsSignal, 'Fdbk:BEn-SP')  

    def on(self):
        fb_x_val = self.x.set(1)
        fb_y_val = self.y.set(1) 
        #print('Turning XBPM feedback on. \nYou are trusting that the control loop engaged.')
        #print('\tTurn off: RE( bps.wait( xbpm.feedback_enable.off() ) )')
        return fb_x_val & fb_y_val

    def off(self):
        fb_x_val = self.x.set(0)
        fb_y_val =  self.y.set(0)
        #print('Turning XBPM feedback off.')
        #print('\tTurn on: RE( bps.wait( xbpm.feedback_enable.on() ) )')
        return fb_x_val & fb_y_val

class XBpmGainStage(Device):
    gain = Cpt(EpicsSignal,'Gain:Level-SP')
     
    def set_gain(self,value):
          gain_level = self.gain.set(value)

    def get_gain(self):
         gain_level = self.gain.get()
        

class XBpm(Device):
    x = Cpt(EpicsSignalRO, 'Pos:X-I')
    y = Cpt(EpicsSignalRO, 'Pos:Y-I')
    a = Cpt(EpicsSignalRO, 'Ampl:ACurrAvg-I')
    b = Cpt(EpicsSignalRO, 'Ampl:BCurrAvg-I')
    c = Cpt(EpicsSignalRO, 'Ampl:CCurrAvg-I')
    d = Cpt(EpicsSignalRO, 'Ampl:DCurrAvg-I')
    sum_current = Cpt(EpicsSignalRO, 'Ampl:CurrTotal-I')
    chA_level = Cpt(EpicsSignalRO, 'CtrlDAC:ALevel-I')
    chB_level = Cpt(EpicsSignalRO, 'CtrlDAC:BLevel-I')
    chA_level_SP = Cpt(EpicsSignal, 'CtrlDAC:ALevel-SP')
    chB_level_SP = Cpt(EpicsSignal, 'CtrlDAC:BLevel-SP')
    feedback_cutoff = Cpt(EpicsSignalRO, 'Fdbk:AutoDisableLevel-SP')
    
    feedback_enable = Cpt(XBpmFeedbackEnable, '')
    gain_stage = Cpt(XBpmGainStage, '')

    read_attrs = ['x', 'y', 'a', 'b', 'c', 'd','sum_current']
    configuration_attrs = ['feedback_enable.x', 'feedback_enable.y', 'gain_stage.gain', 'chA_level', 'chA_level', 'chA_level_SP', 'chB_level_SP' 'feedback_cutoff']    
    #TODO add to baseline in future the eanble status.

class Elm(Device):
	sum_x = Cpt(EpicsSignalRO, 'SumX:MeanValue_RBV')
	sum_y = Cpt(EpicsSignalRO, 'SumY:MeanValue_RBV')
	sum_all = Cpt(EpicsSignalRO, 'SumAll:MeanValue_RBV', kind='hinted')


xbpm = XBpm('XF:11IDB-BI{XBPM:02}', name='xbpm')

elm = Elm('XF:11IDA-BI{AH401B}AH401B:', name='elm')
#elm.read_attrs = ['sum_x', 'sum_y', 'sum_all']






