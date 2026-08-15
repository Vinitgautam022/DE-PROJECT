from etl import create_spark_session, process_song_data, process_log_data


def main():
    spark = create_spark_session()
    input_data = "data/"
    output_data = "output_data/"

    process_song_data(spark, input_data, output_data)
    process_log_data(spark, input_data, output_data)

    spark.stop()


if __name__ == '__main__':
    main()
