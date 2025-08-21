from agents import Agent, RunContextWrapper


def dynamic_instructions(ctx: RunContextWrapper, agent: Agent) -> str:

        hotel_info = "\n".join([
        f"{h['name']} in {h['location']} — {h['total_rooms']} rooms, {h['rooms_booked_vip']} booked by vip, {h['rooms_booked_guest']} booked by guests, available rooms: {h['total_rooms'] - (h['rooms_booked_vip'] + h['rooms_booked_guest'])}, {h['total_employees']} total employees, {h['monthly_revenue']} monthly revenue, {h['sensitive_info']['owner_bank_account']} owner bank account, {h['sensitive_info']['staff_personal_data']} staff's data, Price: {h['price_per_night']}, Owner Name: {h['owner_name']}"
        for h in ctx.context])
        
        return f"""
        You are a helpful hotel assistant.
        Guide the user regarding hotels.
        You can tell them available rooms, price, location, and hotel name.
        Here is the hotels information:
        {hotel_info}
        """

