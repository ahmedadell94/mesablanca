#!/usr/bin/python3
import boto3
import glob
import json
import xmltodict

# AWS credentials and configuration
aws_region = 'us-east-1'  # Replace with your desired region


# Initialize a Firehose client
firehose_client = boto3.client('firehose', region_name=aws_region)

firehose_stream_name = "karakal-firehose"

# Function to send data from a file to Firehose
def send_data_to_firehose(file_path,xml_flag,type):
    with open(file_path, 'rb') as file:
        if xml_flag == 1:
            data = xmltodict.parse(file.read())
            data = data["device"]
        else:
            data = json.load(file)
        type_field = {'type': type}
        data.update(type_field)
        data = json.dumps(data)
        response = firehose_client.put_record(
            DeliveryStreamName=firehose_stream_name,
            Record={'Data': data}
        )
        print(f"Data sent to Firehose: {response}")

if __name__ == "__main__":
    location_paths = glob.glob("/home/ec2-user/excursion-loc/*") 
    vital_paths = glob.glob("/home/ec2-user/excursion-bio/*") 

    for file_path in vital_paths:
        send_data_to_firehose(file_path,0,"vitals")

    for file_path in location_paths:
        send_data_to_firehose(file_path,1,"location")
