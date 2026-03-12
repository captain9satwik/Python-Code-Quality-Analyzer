def l(m):
    print('[LOG]',m)
def e(m):
    print('[ERROR]',m)
def w(m):
    print('[WARN]',m)
l('App started')
l('Loading config')
l('Config loaded')
e('Failed to connect')
w('Retrying connection')
l('Connected')
l('Processing data')
e('Invalid data format')
w('Skipping record')
l('Data processed')
l('App finished')
