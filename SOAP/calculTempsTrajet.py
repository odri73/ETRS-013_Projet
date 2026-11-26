from urllib import request

import flask
from spyne import Application, rpc, ServiceBase, Integer, Iterable, Unicode
from spyne.protocol.soap import Soap11
from spyne.server.wsgi import WsgiApplication
import math



class CalculTempsTrajet(ServiceBase):
    @rpc(Integer, Integer, Integer, _returns=Integer)
    def tempstrajet(ctx, distance, autonomie, temps_rechargement):
        """"Vitesse moyenne définie = 75km/h. Toutes les unités sont en minutes"""
        temps_total_rechargement = math.ceil(distance/autonomie)*temps_rechargement
        tempstrajet_raw= distance/75*60+ temps_total_rechargement
        if tempstrajet_raw%60 == 0:
            tempstrajet = (f"{int(tempstrajet_raw/60)}h")
        if tempstrajet_raw < 60:
            tempstrajet = (f"{int(math.ceil(tempstrajet_raw))}min")
        else:
            tempstrajet = (f"{int(tempstrajet_raw/60)}h{int(tempstrajet_raw%60)}min")
        return tempstrajet


application = Application([CalculTempsTrajet], 'spyne.examples.calculTempsTrajet',
                          in_protocol=Soap11(validator='lxml'),
                          out_protocol=Soap11())
wsgi_application = WsgiApplication(application)



if __name__ == '__main__':
    from wsgiref.simple_server import make_server

    server = make_server('127.0.0.1', 8000, wsgi_application)
    server.serve_forever()
