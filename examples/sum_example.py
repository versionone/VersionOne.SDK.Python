from v1pysdk import V1Meta

v1 = V1Meta(
         address = 'your-server.example.com',
         instance = 'your-instance',
         username = 'yourusername',
         password = 'yourpassword'
         )

term="Actuals.Value.@Sum"
for task in v1.Task.select("Name",term):
    if('Actuals.Value.@Sum' in task.data):
        print task['Name']
        print task['Actuals.Value.@Sum']