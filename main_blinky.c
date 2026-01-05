/*-----------------------------------------------------------*/
/*  IPSA – Year 2 – Real-Time Systems – FreeRTOS Scheduling  */
/*  Custom main_blinky.c implementing Tasks 1..5             */
/*-----------------------------------------------------------*/

#include <stdio.h>
#include <stdlib.h>
#include <time.h>

/* FreeRTOS includes */
#include "FreeRTOS.h"
#include "task.h"

/*-----------------------------------------------------------*/
/* PERIODS (in ms) */
/*-----------------------------------------------------------*/

#define T1_PERIOD 100  // Task 1: highest priority
#define T2_PERIOD 500  // Must be >= 4x freq of T4
#define T3_PERIOD 500  // Must be >= 3x freq of T4
#define T4_PERIOD 2000 // Base period
#define T5_PERIOD 200  // Fixed 200ms (from subject)

/*-----------------------------------------------------------*/
/* PRIORITIES (higher number = higher priority)              */
/* RM: smaller period → higher priority                      */
/*-----------------------------------------------------------*/

#define PRIO_T1 (configMAX_PRIORITIES - 1)
#define PRIO_T5 (configMAX_PRIORITIES - 2)
#define PRIO_T2 (configMAX_PRIORITIES - 3)
#define PRIO_T3 (configMAX_PRIORITIES - 4)
#define PRIO_T4 (configMAX_PRIORITIES - 5)

/*-----------------------------------------------------------*/
/* TASK 1 – Print “Working!”                                 */
/*-----------------------------------------------------------*/

void Task1(void *pv)
{
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(T1_PERIOD);

    for (;;)
    {
        printf("[T1] Working!\n");
        vTaskDelayUntil(&last, period);
    }
}

/*-----------------------------------------------------------*/
/* TASK 2 – Fahrenheit → Celsius                             */
/*-----------------------------------------------------------*/

void Task2(void *pv)
{
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(T2_PERIOD);

    for (;;)
    {
        float f = rand() % 100;
        float c = (f - 32) * (5.0f / 9.0f);

        printf("[T2] F = %.2f → C = %.2f\n", f, c);

        vTaskDelayUntil(&last, period);
    }
}

/*-----------------------------------------------------------*/
/* TASK 3 – Multiply two large random integers               */
/*-----------------------------------------------------------*/

void Task3(void *pv)
{
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(T3_PERIOD);

    for (;;)
    {
        long a = rand();
        long b = rand();
        long long r = (long long)a * (long long)b;

        printf("[T3] %ld * %ld = %lld\n", a, b, r);

        vTaskDelayUntil(&last, period);
    }
}

/*-----------------------------------------------------------*/
/* TASK 4 – Generate + sort 20 integers                      */
/*-----------------------------------------------------------*/

void Task4(void *pv)
{
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(T4_PERIOD);

    int list[20];

    for (;;)
    {
        for (int i = 0; i < 20; i++)
            list[i] = rand() % 100;

        // Bubble sort
        for (int i = 0; i < 19; i++)
            for (int j = 0; j < 19 - i; j++)
                if (list[j] > list[j + 1])
                {
                    int t = list[j];
                    list[j] = list[j + 1];
                    list[j + 1] = t;
                }

        printf("[T4] Sorted list: ");
        for (int i = 0; i < 20; i++)
            printf("%d ", list[i]);
        printf("\n");

        vTaskDelayUntil(&last, period);
    }
}

/*-----------------------------------------------------------*/
/* TASK 5 – Reset task every 200ms                           */
/*-----------------------------------------------------------*/

void Task5(void *pv)
{
    TickType_t last = xTaskGetTickCount();
    const TickType_t period = pdMS_TO_TICKS(T5_PERIOD);

    int reset = 0;

    for (;;)
    {
        printf("[T5] %d\n", reset);
        reset = 0;

        vTaskDelayUntil(&last, period);
    }
}

/*-----------------------------------------------------------*/
/*                      MAIN BLINKY                          */
/*-----------------------------------------------------------*/

void main_blinky(void)
{
    srand(time(NULL));

    /* Create tasks */
    xTaskCreate(Task1, "T1", 2000, NULL, PRIO_T1, NULL);
    xTaskCreate(Task2, "T2", 2000, NULL, PRIO_T2, NULL);
    xTaskCreate(Task3, "T3", 2000, NULL, PRIO_T3, NULL);
    xTaskCreate(Task4, "T4", 2000, NULL, PRIO_T4, NULL);
    xTaskCreate(Task5, "T5", 2000, NULL, PRIO_T5, NULL);

    /* Start scheduler */
    vTaskStartScheduler();

    /* Should never reach here */
    for (;;)
        ;
}
