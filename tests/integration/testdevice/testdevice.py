from ...devisorbase import DeviceBase


class DeviceClass(DeviceBase):
    def init_pre(self):
        self.initNodes = {
            'test': {
                'message': {
                    'valueInit': 'TestDevice is alive',
                },
            },
        }
