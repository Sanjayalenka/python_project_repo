import argparse
from aws_ec2 import get_ec2_instances
from aws_s3 import  s3_bucket_details
from aws_rds import define_rds_instance
from report import save_to_csv


def main():
    parser = argparse.ArgumentParser(description="AWS Inventory Tool")
    parser.add_argument('--region', required=True, help='AWS region, e.g. us-east-1')
    args = parser.parse_args()
    ec2_data = get_ec2_instances(args.region)
    save_to_csv(ec2_data, "ec2_report.csv")
    print("EC2 report saved!")
    s3_bucket = s3_bucket_details()
    save_to_csv(s3_bucket,"s3_bucket.csv")
    print("s3 bucket details saved!")
    rds_instance = define_rds_instance(args.region)
    save_to_csv(rds_instance,"rds_instance.csv")
    print("rds instance details saved!")


if __name__ == "__main__":
    main()