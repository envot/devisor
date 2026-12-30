#!/usr/bin/env python3
# -*- coding: utf-8 -*- 

# Python program to control, monitor and configure devices in an EoT: https://envot.io
# Klemens Schueppert : schueppi@envot.io

import time

from devisor.devisorbase import devisor_import

scpiPackage = devisor_import(None, 'scpi', 'device')

modelDict = {
        'DP832' : {
            'currents' : [3, 3, 3],
            'voltages' : [30, 30, 5],
            },
        'DP831' : {
            'currents' : [5, 2, 2],
            'voltages' : [8, 30, 30],
            },
        'DP822' : {
            'currents' : [5, 16],
            'voltages' : [20, 5],
            },
        'DP821' : {
            'currents' : [10, 10],
            'voltages' : [60, 8],
            },
        'DP813' : {
            'currents' : [20],
            'voltages' : [20],
            },
        'DP813' : {
            'currents' : [10],
            'voltages' : [40],
            },
        }

scpiDict = {
    'measure<c>:voltage' : {
        'valueInit' : 0.,
        'unit' : 'V',
        'selective' : True,
        'settable' : False,
    },
    'measure<c>:current' : {
        'valueInit' : 0.,
        'unit' : 'A',
        'selective' : True,
        'settable' : False,
    },
    'measure<c>:power' : {
        'valueInit' : 0.,
        'unit' : 'W',
        'selective' : True,
        'settable' : False,
    },
    'output<c>:state' : {
        'valueInit' : False,
        'selective' : True,
    },
    'output<c>:ovp:state' : {
        'valueInit' : False,
        'selective' : True,
    },
    'output<c>:ovp:value' : {
        'valueInit' : 0.,
        #'format' : '0.:100e6',
        'unit' : 'V',
        'selective' : True,
    },
    'output<c>:ocp:state' : {
        'valueInit' : False,
        'selective' : True,
    },
    'output<c>:ocp:value' : {
        'valueInit' : 0.,
        #'format' : '0.:100e6',
        'unit' : 'C',
        'selective' : True,
    },
}

class DeviceClass(scpiPackage.DeviceClass):
    def init_scpi_pre(self):
        self.scpiDict = scpiDict
        self.channels = len(modelDict[self.model])
        self.voltages = modelDict[self.model]['voltages']
        self.currents = modelDict[self.model]['currents']
