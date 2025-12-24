# This Makefile for AWS Mesablanca karakal team 

help:		## Show this help.
	@fgrep -h "##" $(MAKEFILE_LIST) | fgrep -v fgrep | sed -e 's/\\$$//' | sed -e 's/##//'

s3Bucket := karakal-firehose-s3
templatesPathOption := --template-body file:///Users/ahmed.adel/Desktop/Mesablanca/templates #--template-url https://mesablanca-karakal-templates.s3.amazonaws.com/data-stream/kinesis.yaml
profile := devops

kinesis-firehose:  ## Create Cloudformation stack to create kinesis firehose and put the data to S3
	aws cloudformation create-stack --stack-name  mesablanca-karakal-kinesis-trial  ${templatesPathOption}/kinesis.yaml  --parameters ParameterKey=s3bucket,ParameterValue=$(s3Bucket) --capabilities CAPABILITY_IAM --profile ${profile}
	aws cloudformation wait stack-create-complete --stack-name mesablanca-karakal-kinesis-trial --profile ${profile}

glue:  ## Create Cloudformation stack to create AWS Glue
	aws cloudformation create-stack --profile ${profile} --stack-name mesablanca-karakal-glue-trial ${templatesPathOption}/glue.yaml --parameters ParameterKey=s3bucket,ParameterValue=$(s3Bucket) --capabilities CAPABILITY_NAMED_IAM --profile ${profile}
	aws cloudformation wait stack-create-complete --stack-name mesablanca-karakal-glue-trial --profile ${profile}


create-infra: kinesis-firehose glue ## Create Infrastructure


delete-infra: ## Delete stacks
	aws cloudformation delete-stack --stack-name mesablanca-karakal-kinesis-trial --profile ${profile}
	aws cloudformation wait stack-delete-complete --stack-name mesablanca-karakal-kinesis-trial --profile ${profile}
	aws cloudformation delete-stack --stack-name mesablanca-karakal-glue-trial --profile ${profile}
	aws cloudformation wait stack-delete-complete --stack-name mesablanca-karakal-glue-trial --profile ${profile}
